"""AAY-08: explicit ASR/NLP failure paths in live and fallback modes."""
from __future__ import annotations

import asyncio
import importlib
import importlib.util
import io
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from groq import APITimeoutError, RateLimitError

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ROOT / "services"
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
    spec = importlib.util.spec_from_file_location(f"{service}_errors_main", service_dir / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[f"{service}_errors_main"] = module
    spec.loader.exec_module(module)
    return TestClient(module.app)


class _FakeClient:
    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def with_options(self, **_kwargs):
        return self

    def _create(self, **kwargs):
        self.calls += 1
        item = self.responses[min(self.calls - 1, len(self.responses) - 1)]
        if isinstance(item, BaseException):
            raise item
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=item))],
            usage=SimpleNamespace(total_tokens=1),
        )


@pytest.mark.parametrize("payload,name,ctype,status", [
    (b"not audio", "clip.wav", "audio/wav", 400),
    (b"", "empty.wav", "audio/wav", 400),
    (WAV, "notes.txt", "text/plain", 400),
])
def test_asr_rejects_corrupt_empty_and_unsupported_uploads(monkeypatch, payload, name, ctype, status):
    monkeypatch.setenv("ASR_MODE", "simulator")
    client = load_app("asr-service")
    response = client.post(
        "/v1/asr/transcribe",
        files={"audio_file": (name, io.BytesIO(payload), ctype)},
    )
    assert response.status_code == status
    assert response.json()["error_code"] in {
        "ASR_UNSUPPORTED_FORMAT", "ASR_EMPTY_FILE", "ASR_INVALID_REQUEST",
    }


def test_asr_live_without_key_and_timeout_are_explicit(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = load_app("asr-service")
    unavailable = client.post(
        "/v1/asr/transcribe",
        files={"audio_file": ("clip.wav", io.BytesIO(WAV), "audio/wav")},
        data={"language": "en"},
    )
    assert unavailable.status_code == 503
    assert unavailable.json()["error_code"] == "ASR_UPSTREAM_UNAVAILABLE"
    assert "Tony's Pizza Kitchen" not in unavailable.text

    import threading
    import core.whisper_engine as whisper_engine

    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.setattr(whisper_engine, "TRANSCRIPTION_TIMEOUT_SECONDS", 0.01)
    monkeypatch.setattr(
        whisper_engine,
        "_live_call",
        lambda *_a, **_k: (threading.Event().wait(0.05), {})[1],
    )
    timed_out = client.post(
        "/v1/asr/transcribe",
        files={"audio_file": ("clip.wav", io.BytesIO(WAV), "audio/wav")},
        data={"language": "en"},
    )
    assert timed_out.status_code == 503
    assert timed_out.json()["error_code"] == "ASR_UPSTREAM_UNAVAILABLE"
    assert "timed out" in timed_out.json()["message"].lower()
    assert "Tony's Pizza Kitchen" not in timed_out.text


def test_asr_oversized_body_without_content_length_is_413(monkeypatch):
    from starlette.requests import Request

    load_app("asr-service")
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


def test_nlp_rejects_empty_oversized_and_malformed_output(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = load_app("nlp-service")
    assert client.post("/v1/nlp/extract", json={"prompt": ""}).status_code == 400
    assert client.post("/v1/nlp/extract", json={"prompt": "   "}).status_code == 400
    assert client.post("/v1/nlp/extract", json={"prompt": "x" * 4001}).status_code == 422

    import core.schema_builder as builder

    fake = _FakeClient(["{not valid json", "{still not valid json"])
    monkeypatch.setattr(builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = asyncio.run(
        builder.extract_storefront_spec("Bakery named Crust and Crumb, sourdough 180")
    )
    assert fake.calls == 2
    assert spec.source == "fallback"
    assert valid is False
    assert issues and all(set(issue) == {"field", "reason"} for issue in issues)


@pytest.mark.asyncio
async def test_nlp_quota_timeout_and_unsupported_category_fall_back(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    load_app("nlp-service")
    import core.schema_builder as builder

    request = httpx.Request("POST", "https://api.groq.com/openai/v1/chat/completions")
    quota = RateLimitError("quota", response=httpx.Response(429, request=request), body=None)
    fake = _FakeClient([quota, quota])
    monkeypatch.setattr(builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )
    assert fake.calls == 2
    assert spec.source == "fallback"
    assert valid is False
    assert any(issue["field"] == "llm" for issue in issues)

    timeout = APITimeoutError(request=request)
    fake = _FakeClient([timeout])
    monkeypatch.setattr(builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )
    assert fake.calls == 1
    assert spec.source == "fallback"
    assert {"field": "llm", "reason": "live extraction timed out"} in issues

    bad_category = json.dumps({
        "shop_name": "Crust and Crumb",
        "category": "toys",
        "products": [{"name": "Sourdough", "price": 180, "currency": "INR"}],
    })
    fake = _FakeClient([bad_category, bad_category])
    monkeypatch.setattr(builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )
    assert fake.calls == 2
    assert spec.source == "fallback"
    assert valid is False
    assert issues and all(set(issue) == {"field", "reason"} for issue in issues)
