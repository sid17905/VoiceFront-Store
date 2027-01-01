"""ASR contract proofs (A1, A2, A6).

Live mode must fail with 503 rather than returning a fabricated transcript.
Simulator mode must be explicit and labelled.
"""
from __future__ import annotations

import io
import sys
from itertools import count
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from types import SimpleNamespace

SERVICE = Path(__file__).resolve().parents[1]  # services/asr-service
if str(SERVICE) not in sys.path:
    sys.path.insert(0, str(SERVICE))

# Reuse the service app loading pattern used by the existing integration test.
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("asr_main_under_test", SERVICE / "main.py")
module = importlib.util.module_from_spec(spec)
sys.modules["asr_main_under_test"] = module
spec.loader.exec_module(module)
client = TestClient(module.app)

WAV = b"RIFF" + (36).to_bytes(4, "little") + b"WAVEfmt " + b"\x10\x00\x00\x00" + b"\x00" * 60
_request_counter = count()


def post(data: bytes, name="clip.wav", ctype="audio/wav", params=None):
    return client.post(
        "/v1/asr/transcribe",
        files={"audio_file": (name, io.BytesIO(data), ctype)},
        data=params or {},
        headers={"X-Forwarded-For": f"test-client-{next(_request_counter)}"},
    )


def test_health_reports_actual_mode_without_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.setenv("ASR_MODE", "live")
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "live"


def test_simulator_mode_is_explicit(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    r = post(WAV)
    assert r.status_code == 200
    body = r.json()
    assert body["mode"] == "simulator"
    assert body["warning"]


@pytest.mark.parametrize("hint,expected", [
    ("en-IN", "en"),
    ("hi_IN", "hi"),
    ("mr", "mr"),
])
def test_simulator_normalizes_language_hints(monkeypatch, hint, expected):
    monkeypatch.setenv("ASR_MODE", "simulator")
    response = post(WAV, params={"language": hint})
    assert response.status_code == 200
    assert response.json()["language"] == expected


def test_rejects_language_outside_approved_scope(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    response = post(WAV, params={"language": "ta-IN"})
    assert response.status_code == 400
    assert response.json()["error_code"] == "ASR_UNSUPPORTED_LANGUAGE"


@pytest.mark.parametrize("reported,expected", [
    ("English", "en"),
    ("hi-IN", "hi"),
    ("Marathi", "mr"),
    ("ta-IN", "ta"),
    (None, "unknown"),
    ("", "unknown"),
])
def test_detected_language_is_reported_without_request_fallback(reported, expected):
    from core.whisper_engine import _detected_language

    assert _detected_language(SimpleNamespace(language=reported)) == expected


@pytest.mark.parametrize("raw,expected", [
    ("कीमत ₹२९९ और Rs. ४५", "कीमत Rs 299 और Rs 45"),
    ("INR १,२५० / rupees ५०", "Rs 1,250 / Rs 50"),
    ("Rs. 299 only", "Rs 299 only"),
])
def test_transcript_currency_and_unicode_digit_normalization(raw, expected):
    from core.normalize import normalize_transcript

    assert normalize_transcript(raw) == expected


def test_live_mode_without_key_is_503(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    r = post(WAV, params={"language": "en"})
    assert r.status_code == 503
    assert r.json()["error_code"] == "ASR_UPSTREAM_UNAVAILABLE"


def test_live_mode_never_returns_canned_text(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    r = post(WAV)
    assert "Tony's Pizza Kitchen" not in r.text


def test_live_mode_missing_tenacity_is_503(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.setitem(sys.modules, "tenacity", None)
    r = post(WAV, params={"language": "en"})
    assert r.status_code == 503
    assert r.json()["error_code"] == "ASR_UPSTREAM_UNAVAILABLE"


def test_rejects_non_audio_payload(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    r = post(b"this is not audio at all, really", name="x.wav")
    assert r.status_code == 400
    assert r.json()["error_code"] == "ASR_UNSUPPORTED_FORMAT"


def test_rejects_empty_payload(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    r = post(b"", name="empty.wav")
    assert r.status_code == 400


def test_rejects_unsupported_extension(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    r = post(WAV, name="notes.txt", ctype="text/plain")
    assert r.status_code == 400


@pytest.mark.parametrize("name,ctype", [
    ("a.mp3", "audio/mpeg"),
    ("a.ogg", "audio/ogg"),
    ("a.webm", "audio/webm"),
])
def test_accepts_supported_types_in_simulator(monkeypatch, name, ctype):
    monkeypatch.setenv("ASR_MODE", "simulator")
    magic = {"a.mp3": b"ID3" + b"\x00" * 60,
             "a.ogg": b"OggS" + b"\x00" * 60,
             "a.webm": b"\x1a\x45\xdf\xa3" + b"\x00" * 60}[name]
    r = post(magic, name=name, ctype=ctype)
    assert r.status_code == 200


@pytest.mark.parametrize("raw,expected", [
    ("कपड़े की दुकान", "कपड़े की दुकान"),
    ("INR sensor and Rupees Notebook at Rs 100", "INR sensor and Rupees Notebook at Rs 100"),
    ("price is 299 रुपये", "price is 299 Rs"),
    ("रुपये ५० और रु. २०", "Rs 50 और Rs 20"),
    ("Rs. 299", "Rs 299"),
])
def test_normalization_preserves_non_currency_words(raw, expected):
    from core.normalize import normalize_transcript

    assert normalize_transcript(raw) == expected


def test_simulator_warning_and_explicit_mode_are_present(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    body = post(WAV).json()
    assert body["mode"] == "simulator"
    assert body["warning"] and "synthetic" in body["warning"].lower()


def test_multilingual_stubs_document_deferred_components():
    from core import multilingual_asr

    assert multilingual_asr.DEFERRED_COMPONENTS == ("IndicLID", "IndicXlit")
    with pytest.raises(NotImplementedError):
        multilingual_asr.detect_language(b"")
    assert multilingual_asr.transliterate_text("नमस्ते", "hi") == "नमस्ते"


def test_language_hint_outside_scope_is_explicit_400(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    r = post(WAV, params={"language": "ta"})
    assert r.status_code == 400
    assert r.json()["error_code"] == "ASR_UNSUPPORTED_LANGUAGE"


def test_live_upstream_timeout_is_explicit_503(monkeypatch):
    import threading
    import core.whisper_engine as whisper_engine

    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.setattr(whisper_engine, "TRANSCRIPTION_TIMEOUT_SECONDS", 0.01)
    monkeypatch.setattr(
        whisper_engine,
        "_live_call",
        lambda *_a, **_k: (threading.Event().wait(0.05), {})[1],
    )

    r = post(WAV, params={"language": "en"})

    assert r.status_code == 503
    assert r.json()["error_code"] == "ASR_UPSTREAM_UNAVAILABLE"
    assert "timed out" in r.json()["message"].lower()
    assert "Tony's Pizza Kitchen" not in r.text


def test_oversized_body_without_content_length_is_413(monkeypatch):
    import asyncio
    from fastapi import HTTPException
    from starlette.requests import Request
    import routers.transcribe as transcribe_router

    class _Upload:
        filename = "large.wav"
        content_type = "audio/wav"

        async def read(self, _size=-1):
            return WAV + b"\x00" * 128

    monkeypatch.setattr(transcribe_router, "MAX_FILE_SIZE_BYTES", 64)
    request = Request({
        "type": "http",
        "method": "POST",
        "path": "/v1/asr/transcribe",
        "headers": [],
        "query_string": b"",
        "scheme": "http",
        "server": ("testserver", 80),
        "client": ("testclient", 123),
    })

    with pytest.raises(HTTPException) as exc:
        asyncio.run(transcribe_router.transcribe_audio_endpoint(
            request,
            audio_file=_Upload(),
            shop_id=None,
            language="en",
        ))

    assert exc.value.status_code == 413
    assert exc.value.detail["error_code"] == "ASR_FILE_TOO_LARGE"
