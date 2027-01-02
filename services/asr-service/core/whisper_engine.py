"""ASR engine — live Whisper via Groq, or an explicit simulator.

Modes (A1):
  ASR_MODE=live        (default) real transcription; upstream failures raise
                       AsrUnavailable -> HTTP 503. Never fabricates content.
  ASR_MODE=simulator   returns a fixed transcript and says so in `mode`.

The previous behaviour returned the canned transcript on *any* failure with
HTTP 200, which meant an API outage silently produced fake menu data
downstream. That path no longer exists.
"""
from __future__ import annotations

import asyncio
import logging
import os
import time

from core.normalize import normalize_transcript

logger = logging.getLogger(__name__)

DEFAULT_PROMPT = (
    "The audio describes a retail shop or storefront, including its name, "
    "items for sale, prices, location, and opening hours."
)
PLACEHOLDER_KEYS = {"", "mock", "placeholder", "your_groq_api_key_here"}
SUPPORTED_LANGUAGE_HINTS = {"en", "hi", "mr"}
LIVE_CALL_TIMEOUT_SECONDS = 25
TRANSCRIPTION_TIMEOUT_SECONDS = 45
LANGUAGE_ALIASES = {
    "english": "en",
    "hindi": "hi",
    "marathi": "mr",
    "en-in": "en",
    "en-us": "en",
    "en-gb": "en",
    "hi-in": "hi",
    "mr-in": "mr",
}

SIMULATED_TEXT = (
    "Welcome to Tony's Pizza Kitchen. We serve fresh Margherita Pizza for "
    "Rs 299 and Pasta for Rs 249. Open every day 10 AM to 10 PM. "
    "Contact 9876543210."
)


class AsrUnavailable(RuntimeError):
    """Raised when live transcription cannot be performed."""


class UnsupportedLanguage(ValueError):
    """Raised when an ASR language hint is outside the approved scope."""


def mode() -> str:
    value = os.getenv("ASR_MODE", "live").strip().lower()
    return value if value in {"live", "simulator"} else "live"


def _key() -> str:
    return os.getenv("GROQ_API_KEY", "").strip()


def normalize_language_hint(language: str | None) -> str | None:
    """Return an approved language code, or None when no hint was supplied."""
    if language is None or not language.strip():
        return None
    cleaned = language.strip().lower().replace("_", "-")
    canonical = LANGUAGE_ALIASES.get(cleaned, cleaned.split("-", 1)[0])
    if canonical not in SUPPORTED_LANGUAGE_HINTS:
        raise UnsupportedLanguage(f"unsupported ASR language: {language}")
    return canonical


def _detected_language(response) -> str:
    """Report Whisper's language evidence without substituting the request hint."""
    detected = getattr(response, "language", None)
    if not isinstance(detected, str) or not detected.strip():
        return "unknown"
    cleaned = detected.strip().lower().replace("_", "-")
    return LANGUAGE_ALIASES.get(cleaned, cleaned.split("-", 1)[0])


def _simulator_response(language: str) -> dict:
    return {
        "transcript": normalize_transcript(SIMULATED_TEXT),
        "language": language,
        "confidence": 0.0,
        "mode": "simulator",
        "segments": [{"id": 0, "start": 0.0, "end": 4.5, "text": SIMULATED_TEXT}],
        "warning": "ASR_MODE=simulator: this transcript is synthetic.",
    }


def _live_call(
    file_bytes: bytes, filename: str, language: str | None, api_key: str | None = None,
) -> dict:
    """Synchronous Groq call — executed in a worker thread (A4)."""
    try:
        from common_utils.groq_client import GroqNotConfigured, client as groq_client, model
    except ImportError as exc:  # pragma: no cover - standalone
        raise AsrUnavailable("common_utils is not importable") from exc

    try:
        client = groq_client(api_key) if api_key else groq_client()
    except GroqNotConfigured as exc:
        raise AsrUnavailable(str(exc)) from exc

    kwargs = {
        "file": (filename, file_bytes),
        "model": model("asr"),
        "prompt": DEFAULT_PROMPT,
        "response_format": "verbose_json",
        "temperature": 0.0,
    }
    language_hint = normalize_language_hint(language)
    if language_hint:
        kwargs["language"] = language_hint

    response = client.with_options(
        timeout=LIVE_CALL_TIMEOUT_SECONDS, max_retries=0
    ).audio.transcriptions.create(**kwargs)
    text = getattr(response, "text", "") or ""
    return {
        "transcript": normalize_transcript(text),
        "language": _detected_language(response),
        "confidence": 0.0,   # Whisper does not expose a calibrated score
        "mode": "live",
        "segments": getattr(response, "segments", []) or [],
    }


async def transcribe_audio(
    file_bytes: bytes,
    filename: str,
    language: str | None = None,
    api_key: str | None = None,
) -> dict:
    """Transcribe audio. Raises AsrUnavailable when live mode cannot proceed."""
    language = normalize_language_hint(language)
    if mode() == "simulator":
        return _simulator_response(language or "en")

    if not file_bytes:
        raise AsrUnavailable("empty audio payload")

    try:
        from tenacity import (
            retry,
            retry_if_exception_type,
            stop_after_attempt,
            wait_exponential,
        )
    except ImportError as exc:  # pragma: no cover
        raise AsrUnavailable("tenacity package is not installed") from exc

    try:
        from groq import APIConnectionError, APITimeoutError, RateLimitError
    except ImportError:  # pragma: no cover - offline/optional SDK
        class APIConnectionError(Exception):
            pass

        class APITimeoutError(Exception):
            pass

        class RateLimitError(Exception):
            pass

    call = retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        retry=retry_if_exception_type((RateLimitError, APITimeoutError, APIConnectionError)),
        reraise=True,
    )(_live_call)

    started = time.monotonic()
    try:
        result = await asyncio.wait_for(
            asyncio.to_thread(call, file_bytes, filename, language, api_key),
            timeout=TRANSCRIPTION_TIMEOUT_SECONDS,
        )
    except (asyncio.TimeoutError, TimeoutError) as exc:
        logger.error("live transcription timed out after %ds", TRANSCRIPTION_TIMEOUT_SECONDS)
        raise AsrUnavailable("transcription service timed out") from exc
    except Exception as exc:
        logger.error("live transcription failed: %s", type(exc).__name__)
        raise AsrUnavailable("transcription service unavailable") from exc

    logger.info("transcription complete in %dms", int((time.monotonic() - started) * 1000))
    return result
