"""SID-05: protected publish/scrape routes and production fail-closed behavior."""
from __future__ import annotations

import importlib
import importlib.util
import logging
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ROOT / "services"
if str(ROOT / "packages") not in sys.path:
    sys.path.insert(0, str(ROOT / "packages"))


def load_service_app(service: str) -> TestClient:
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
    spec = importlib.util.spec_from_file_location(f"{service}_main_sid05", service_dir / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return TestClient(module.app)


def assert_error(response, status_code: int, error_code: str) -> None:
    assert response.status_code == status_code, response.text
    body = response.json()
    assert set(body) == {"error_code", "message"}
    assert body["error_code"] == error_code


@pytest.mark.parametrize("service,path,payload,success_code,success_error", [
    (
        "publish-service", "/v1/publish", {"version_id": "sid05-missing-version"},
        404, "PUBLISH_BUNDLE_NOT_FOUND",
    ),
    (
        "layout-service", "/v1/layout/scrape",
        {"url": "http://127.0.0.1/", "selector": "body"},
        400, "SCRAPER_URL_REJECTED",
    ),
])
def test_protected_routes_reject_missing_and_invalid_keys(
    monkeypatch, service, path, payload, success_code, success_error,
):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.setenv("INTERNAL_API_KEY", "sid05-test-secret")
    client = load_service_app(service)

    missing = client.post(path, json=payload)
    assert_error(missing, 401, "UNAUTHORIZED")
    assert "sid05-test-secret" not in missing.text

    invalid = client.post(path, json=payload, headers={"X-API-Key": "wrong-key"})
    assert_error(invalid, 401, "UNAUTHORIZED")
    assert "sid05-test-secret" not in invalid.text

    accepted = client.post(path, json=payload, headers={"X-API-Key": "sid05-test-secret"})
    assert_error(accepted, success_code, success_error)


@pytest.mark.parametrize("service,path,payload", [
    ("publish-service", "/v1/publish", {"version_id": "sid05-missing-version"}),
    ("layout-service", "/v1/layout/scrape", {"url": "http://127.0.0.1/", "selector": "body"}),
])
def test_production_without_internal_api_key_fails_closed(monkeypatch, service, path, payload):
    monkeypatch.setenv("ENV", "production")
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    response = load_service_app(service).post(path, json=payload)
    assert_error(response, 503, "AUTH_NOT_CONFIGURED")


@pytest.mark.parametrize("service,path,payload", [
    ("publish-service", "/v1/publish", {"version_id": "sid05-missing-version"}),
    ("layout-service", "/v1/layout/scrape", {"url": "http://127.0.0.1/", "selector": "body"}),
])
def test_development_without_key_remains_available(monkeypatch, service, path, payload):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    response = load_service_app(service).post(path, json=payload)
    assert response.status_code in (400, 404)


@pytest.mark.parametrize("service,path,payload,expected_error", [
    ("publish-service", "/v1/publish", {"version_id": "sid05-missing-version"}, "PUBLISH_BUNDLE_NOT_FOUND"),
    ("layout-service", "/v1/layout/scrape", {"url": "http://127.0.0.1/", "selector": "body"}, "SCRAPER_URL_REJECTED"),
])
def test_key_routes_return_429_after_rate_limit(monkeypatch, service, path, payload, expected_error):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    client = load_service_app(service)
    for _ in range(5):
        response = client.post(path, json=payload)
        assert response.status_code in (400, 404), response.text
    limited = client.post(path, json=payload)
    assert_error(limited, 429, "RATE_LIMITED")
    assert limited.headers["Retry-After"] == "60"


@pytest.mark.parametrize("service,path", [
    ("publish-service", "/v1/publish"),
    ("layout-service", "/v1/layout/scrape"),
])
def test_key_routes_enforce_body_caps(monkeypatch, service, path):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    response = load_service_app(service).post(
        path, content=b"x" * 9000, headers={"Content-Type": "application/json"},
    )
    assert_error(response, 413, "REQUEST_TOO_LARGE")


class _LogCapture(logging.Handler):
    def __init__(self):
        super().__init__()
        self.messages: list[str] = []

    def emit(self, record):
        self.messages.append(self.format(record))


def test_api_key_does_not_leak_into_logs_or_responses(monkeypatch):
    monkeypatch.setenv("ENV", "dev")
    monkeypatch.setenv("INTERNAL_API_KEY", "sid05-log-secret")
    client = load_service_app("publish-service")
    handler = _LogCapture()
    root = logging.getLogger()
    root.addHandler(handler)
    try:
        bad = client.post(
            "/v1/publish", json={"version_id": "sid05-missing-version"},
            headers={"X-API-Key": "wrong-key"},
        )
        good = client.post(
            "/v1/publish", json={"version_id": "sid05-missing-version"},
            headers={"X-API-Key": "sid05-log-secret"},
        )
    finally:
        root.removeHandler(handler)
    assert "sid05-log-secret" not in bad.text
    assert "sid05-log-secret" not in good.text
    assert "sid05-log-secret" not in "\n".join(handler.messages)
