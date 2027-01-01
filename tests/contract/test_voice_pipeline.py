"""Voice pipeline contract tests (AAY-09).

Exercises the multipart ASR upload fields, approved language normalization,
simulator transcript handoff into NLP (transcript field and fallback spec), and
fail-closed live ASR failure behavior.
"""
from __future__ import annotations

import importlib
import importlib.util
import io
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ROOT / "services"
sys.path.insert(0, str(ROOT / "packages"))

WAV = b"RIFF" + (36).to_bytes(4, "little") + b"WAVEfmt " + b"\x10\x00\x00\x00" + b"\x00" * 60


def load_app(service: str):
    service_dir = SERVICES / service
    sys.path[:] = [
        p for p in sys.path
        if str(Path(p).resolve()) not in {
            str(d.resolve()) for d in SERVICES.iterdir() if d.is_dir()
        }
    ]
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "packages"))
    sys.path.insert(0, str(service_dir))
    for name in list(sys.modules):
        if name in ("core", "routers", "main") or name.startswith(("core.", "routers.")):
            del sys.modules[name]
    importlib.invalidate_caches()
    spec = importlib.util.spec_from_file_location(f"{service}_voice_main", service_dir / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[f"{service}_voice_main"] = module
    spec.loader.exec_module(module)
    return TestClient(module.app)


@pytest.mark.parametrize("hint,expected", [
    ("en-IN", "en"),
    ("hi_IN", "hi"),
    ("mr", "mr"),
])
def test_asr_multipart_language_is_normalized(monkeypatch, hint, expected):
    monkeypatch.setenv("ASR_MODE", "simulator")
    client = load_app("asr-service")

    response = client.post(
        "/v1/asr/transcribe",
        files={"audio_file": ("clip.wav", io.BytesIO(WAV), "audio/wav")},
        data={"language": hint},
    )

    assert response.status_code == 200
    assert response.json()["language"] == expected
    assert response.json()["mode"] == "simulator"
    assert response.json()["warning"]


def test_simulator_transcript_flows_to_nlp_transcript_fallback(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "simulator")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    asr = load_app("asr-service")
    asr_response = asr.post(
        "/v1/asr/transcribe",
        files={"audio_file": ("clip.wav", io.BytesIO(WAV), "audio/wav")},
        data={"language": "en"},
    )
    assert asr_response.status_code == 200
    asr_body = asr_response.json()
    assert asr_body["mode"] == "simulator"
    assert asr_body["warning"]
    transcript = asr_body["transcript"]

    nlp = load_app("nlp-service")
    nlp_response = nlp.post(
        "/v1/nlp/extract",
        json={"transcript": transcript, "language": "en"},
    )

    assert nlp_response.status_code == 200
    body = nlp_response.json()
    assert body["raw_prompt"] == transcript
    spec = body["storefront_spec"]
    assert spec["source"] == "fallback"
    assert spec["category"] == "food"
    assert spec["shop_name"]
    assert spec["products"]
    assert all(set(item) == {"field", "reason"} for item in body["invalid_fields"])


def test_live_asr_failure_returns_503_without_fabricated_transcript(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = load_app("asr-service")

    response = client.post(
        "/v1/asr/transcribe",
        files={"audio_file": ("clip.wav", io.BytesIO(WAV), "audio/wav")},
        data={"language": "en"},
    )

    assert response.status_code == 503
    body = response.json()
    assert body["error_code"] == "ASR_UPSTREAM_UNAVAILABLE"
    assert "transcript" not in body
    assert "Tony's Pizza Kitchen" not in response.text
