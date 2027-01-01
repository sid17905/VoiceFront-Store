"""SID-07 — dependency failures propagate honestly and failed gates are logged."""
from __future__ import annotations

import importlib
import importlib.util
import io
import logging
import sys
import types
from contextlib import contextmanager
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ROOT / "services"
if str(ROOT / "packages") not in sys.path:
    sys.path.insert(0, str(ROOT / "packages"))

WAV = b"RIFF" + (36).to_bytes(4, "little") + b"WAVEfmt " + b"\x10\x00\x00\x00" + b"\x00" * 60


def load_app(service: str):
    service_dir = SERVICES / service
    service_dirs = {str(d.resolve()) for d in SERVICES.iterdir() if d.is_dir()}
    sys.path[:] = [p for p in sys.path if str(Path(p).resolve()) not in service_dirs]
    for entry in (str(ROOT), str(ROOT / "packages"), str(service_dir)):
        if entry not in sys.path:
            sys.path.insert(0, entry)
    for name in list(sys.modules):
        if name in ("core", "routers", "main") or name.startswith(("core.", "routers.")):
            del sys.modules[name]
    importlib.invalidate_caches()
    spec = importlib.util.spec_from_file_location(f"{service}_main_sid07", service_dir / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.app


class _LogCapture(logging.Handler):
    def __init__(self, messages: list[str]):
        super().__init__()
        self.messages = messages

    def emit(self, record: logging.LogRecord) -> None:
        self.messages.append(record.getMessage())


@contextmanager
def captured_logs():
    messages: list[str] = []
    handler = _LogCapture(messages)
    root = logging.getLogger()
    root.addHandler(handler)
    previous_level = root.level
    root.setLevel(logging.INFO)
    try:
        yield messages
    finally:
        root.removeHandler(handler)
        root.setLevel(previous_level)


def assert_logged(messages: list[str], *, path: str, status: int) -> None:
    expected = f"path={path} status={status}"
    assert any(expected in message for message in messages), messages


def test_asr_live_unavailable_propagates_503_and_logs(monkeypatch):
    monkeypatch.setenv("ASR_MODE", "live")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = TestClient(load_app("asr-service"))
    with captured_logs() as messages:
        response = client.post(
            "/v1/asr/transcribe",
            files={"audio_file": ("a.wav", io.BytesIO(WAV), "audio/wav")},
        )
    assert response.status_code == 503
    assert response.json() == {
        "error_code": "ASR_UPSTREAM_UNAVAILABLE",
        "message": "Transcription service is unavailable.",
    }
    assert_logged(messages, path="/v1/asr/transcribe", status=503)


def test_nlp_fallback_is_explicit_and_logged(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = TestClient(load_app("nlp-service"))
    with captured_logs() as messages:
        response = client.post(
            "/v1/nlp/extract",
            json={"prompt": "Asha Pharmacy. Thermometer Rs 120. WhatsApp 919876543210."},
        )
    assert response.status_code == 200
    assert response.json()["storefront_spec"]["source"] == "fallback"
    assert any("NLP mode=fallback reason=not_configured" in message for message in messages), messages
    assert_logged(messages, path="/v1/nlp/extract", status=200)


def test_layout_render_failure_propagates_500_and_logs(monkeypatch):
    monkeypatch.delenv("LAYOUT_APPROVED_COMPONENTS", raising=False)
    client = TestClient(load_app("layout-service"))
    generate = sys.modules["routers.generate"]

    def boom(*args, **kwargs):
        raise RuntimeError("template exploded")

    monkeypatch.setattr(generate, "render", boom)
    with captured_logs() as messages:
        response = client.post(
            "/v1/layout/generate",
            json={
                "shop_name": "Asha Pharmacy",
                "category": "pharmacy",
                "products": [{"name": "Thermometer", "price": 120}],
            },
        )
    assert response.status_code == 500
    assert response.json()["error_code"] == "LAYOUT_RENDER_FAILED"
    assert "template exploded" not in response.text
    assert any("layout render/storage failed type=RuntimeError" in message for message in messages), messages
    assert_logged(messages, path="/v1/layout/generate", status=500)


def test_qa_rejects_invalid_and_missing_versions_and_logs(monkeypatch, tmp_path):
    monkeypatch.setenv("QA_HISTORY_PATH", str(tmp_path / "qa.db"))
    client = TestClient(load_app("qa-service"))
    with captured_logs() as messages:
        empty = client.post("/v1/qa/run", json={})
        missing = client.post("/v1/qa/run", json={"version_id": "sid07-missing-version"})
        traversal = client.post("/v1/qa/run", json={"version_id": "../escape"})
    assert (empty.status_code, empty.json()["error_code"]) == (400, "QA_INVALID_REQUEST")
    assert (missing.status_code, missing.json()["error_code"]) == (404, "QA_VERSION_NOT_FOUND")
    assert (traversal.status_code, traversal.json()["error_code"]) == (400, "QA_INVALID_REQUEST")
    assert_logged(messages, path="/v1/qa/run", status=400)
    assert_logged(messages, path="/v1/qa/run", status=404)


def test_qa_pipeline_failure_and_failed_audit_propagate_and_log(monkeypatch, tmp_path):
    monkeypatch.setenv("QA_HISTORY_PATH", str(tmp_path / "qa.db"))
    client = TestClient(load_app("qa-service"))
    qa_router = sys.modules["routers.qa"]
    detect_engine = sys.modules["core.detect_engine"]

    def unavailable(*args, **kwargs):
        raise qa_router.QaViolationError(
            "QA_DETECT_PIPELINE_FAILURE",
            "The browser audit could not complete.",
        )

    monkeypatch.setattr(qa_router, "detect_violations", unavailable)
    with captured_logs() as messages:
        failed = client.post(
            "/v1/qa/run",
            json={"html": "<html><body><main><h1>x</h1></main></body></html>"},
        )
    assert (failed.status_code, failed.json()["error_code"]) == (500, "QA_DETECT_PIPELINE_FAILURE")
    assert_logged(messages, path="/v1/qa/run", status=500)

    violation = detect_engine.Violation(
        rule_id="wcag-2.2-aa-contrast-001",
        severity="critical",
        viewport_width=320,
    )
    monkeypatch.setattr(qa_router, "detect_violations", lambda *args, **kwargs: [violation])
    with captured_logs() as messages:
        report = client.post(
            "/v1/qa/run",
            json={"html": "<html><body><main><h1>x</h1></main></body></html>"},
        )
    assert report.status_code == 200
    assert report.json()["status"] == "FAILED"
    assert report.json()["qa_report"]["passed"] is False
    assert any("status=FAILED" in message for message in messages), messages


def test_publish_blocks_unavailable_or_failed_qa_before_upload(monkeypatch):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    monkeypatch.setenv("PUBLISH_DOMAIN", "storefront.example.test")
    client = TestClient(load_app("publish-service"))
    publish_router = sys.modules["routers.publish"]
    events: list[tuple[str, str]] = []
    uploads: list[str] = []

    def recording_upload(content, version_id, slug, domain):
        events.append(("upload", version_id))
        uploads.append(version_id)
        return types.SimpleNamespace(
            live_url=f"https://storefront.example.test/storefronts/{version_id}/index.html",
            published_at="2026-12-29T00:00:00+00:00",
        )

    monkeypatch.setattr(publish_router, "load_bundle", lambda version_id: "<html>audited</html>")
    monkeypatch.setattr(publish_router, "publish_storefront", recording_upload)
    monkeypatch.setenv("QA_URL", "http://qa.example.test")

    failed_qa = httpx.Response(
        200,
        json={"qa_report": {"passed": False, "critical_violations": 1}},
        request=httpx.Request("POST", "http://qa.example.test/v1/qa/run"),
    )
    monkeypatch.setattr(publish_router.httpx, "post", lambda *args, **kwargs: failed_qa)
    with captured_logs() as messages:
        failed = client.post("/v1/publish", json={"version_id": "v1"})
    assert (failed.status_code, failed.json()["error_code"]) == (409, "PUBLISH_QA_NOT_PASSED")
    assert uploads == []
    assert_logged(messages, path="/v1/publish", status=409)

    def connect_error(*args, **kwargs):
        raise httpx.ConnectError("offline")

    monkeypatch.setattr(publish_router.httpx, "post", connect_error)
    with captured_logs() as messages:
        unavailable = client.post("/v1/publish", json={"version_id": "v1"})
    assert (unavailable.status_code, unavailable.json()["error_code"]) == (502, "PUBLISH_QA_UNAVAILABLE")
    assert uploads == []
    assert_logged(messages, path="/v1/publish", status=502)

    monkeypatch.delenv("QA_URL", raising=False)
    with captured_logs() as messages:
        unconfigured = client.post("/v1/publish", json={"version_id": "v1"})
    assert (unconfigured.status_code, unconfigured.json()["error_code"]) == (503, "PUBLISH_QA_UNAVAILABLE")
    assert uploads == []
    assert_logged(messages, path="/v1/publish", status=503)

    def invalid_or_missing(version_id):
        if version_id == "bad id":
            raise ValueError("invalid version_id")
        raise FileNotFoundError(version_id)

    monkeypatch.setattr(publish_router, "load_bundle", invalid_or_missing)
    with captured_logs() as messages:
        invalid = client.post("/v1/publish", json={"version_id": "bad id"})
        missing = client.post("/v1/publish", json={"version_id": "missing"})
    assert (invalid.status_code, invalid.json()["error_code"]) == (400, "PUBLISH_INVALID_REQUEST")
    assert (missing.status_code, missing.json()["error_code"]) == (404, "PUBLISH_BUNDLE_NOT_FOUND")
    assert uploads == []
    assert_logged(messages, path="/v1/publish", status=400)
    assert_logged(messages, path="/v1/publish", status=404)


def test_publish_runs_qa_before_upload_and_logs_completion(monkeypatch):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    monkeypatch.setenv("PUBLISH_DOMAIN", "storefront.example.test")
    monkeypatch.setenv("PUBLISH_S3_BUCKET", "test-bucket")
    monkeypatch.setenv("PUBLISH_CLOUDFRONT_DIST_ID", "EXAMPLE123")
    monkeypatch.setenv("PUBLISH_AWS_REGION", "ap-south-1")
    monkeypatch.setenv("QA_URL", "http://qa.example.test")
    client = TestClient(load_app("publish-service"))
    publish_router = sys.modules["routers.publish"]
    events: list[tuple[str, str]] = []

    def recording_upload(content, version_id, slug, domain):
        events.append(("upload", version_id))
        return types.SimpleNamespace(
            live_url=f"https://storefront.example.test/storefronts/{version_id}/index.html",
            published_at="2026-12-29T00:00:00+00:00",
        )

    def passing_qa(url, **kwargs):
        events.append(("qa", url))
        return httpx.Response(
            200,
            json={"qa_report": {"passed": True, "critical_violations": 0}},
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr(publish_router, "load_bundle", lambda version_id: "<html>audited</html>")
    monkeypatch.setattr(publish_router, "publish_storefront", recording_upload)
    monkeypatch.setattr(publish_router.httpx, "post", passing_qa)
    with captured_logs() as messages:
        published = client.post("/v1/publish", json={"version_id": "v1"})
    assert published.status_code == 200
    assert published.json()["live_url"].endswith("/storefronts/v1/index.html")
    assert events == [("qa", "http://qa.example.test/v1/qa/run"), ("upload", "v1")]
    assert any("publish version=v1 status=complete" in message for message in messages), messages


def test_auth_and_rate_limit_gates_are_logged(monkeypatch):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.setenv("INTERNAL_API_KEY", "sid07-log-secret")
    client = TestClient(load_app("publish-service"))
    with captured_logs() as messages:
        rejected = client.post(
            "/v1/publish",
            json={"version_id": "v1"},
            headers={"X-API-Key": "wrong"},
        )
    assert (rejected.status_code, rejected.json()["error_code"]) == (401, "UNAUTHORIZED")
    assert "sid07-log-secret" not in "\n".join(messages)
    assert_logged(messages, path="/v1/publish", status=401)

    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    client = TestClient(load_app("publish-service"))
    with captured_logs() as messages:
        for _ in range(5):
            assert client.post("/v1/publish", json={"version_id": "sid07-missing"}).status_code == 404
        limited = client.post("/v1/publish", json={"version_id": "sid07-missing"})
    assert (limited.status_code, limited.json()["error_code"]) == (429, "RATE_LIMITED")
    assert_logged(messages, path="/v1/publish", status=429)
