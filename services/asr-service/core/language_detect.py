from __future__ import annotations


def detect_language(audio_bytes: bytes, default: str = "en") -> str:
    """Return the caller-provided default; IndicLID is not implemented.

    Whisper's verbose_json response is the language evidence used by this
    service (see whisper_engine._detected_language). No local IndicLID model
    runs here, so this helper is not used to override Whisper evidence.
    """
    return default
