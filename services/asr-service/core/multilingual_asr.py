"""Documented extension points for multilingual ASR.

This service supports English, Hindi and Marathi language hints for Groq
Whisper (see whisper_engine.py). Two planned components are not implemented
and must not be presented as working:

- IndicLID (Indic language identification)
- IndicXlit (Indic transliteration)

The helpers stay as explicit seams for a later phase.
"""

from __future__ import annotations

SUPPORTED_INDIC_LANGUAGES = ["hi", "mr", "en"]
DEFERRED_COMPONENTS = ("IndicLID", "IndicXlit")


def detect_language(audio_sample: bytes) -> None:
    """IndicLID is not implemented; callers must pass an explicit hint."""
    raise NotImplementedError("IndicLID language detection is not implemented")


def transliterate_text(text: str, source_lang: str, target_lang: str = "en") -> str:
    """IndicXlit transliteration is not implemented; text is unchanged."""
    return text
