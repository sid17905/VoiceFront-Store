"""API contract tests (T5).

These assert the wire contracts in docs/procedure/api_contracts.md, including
the error paths the audit found untested. Each service is loaded in isolation
through the same loader the e2e suite uses, because all five define a
top-level `core` namespace package.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ROOT / "services"
sys.path.insert(0, str(ROOT / "packages"))

from common_utils.service_app import create_app


def assert_error_envelope(response, expected_code: str):
    body = response.json()
    assert set(body) == {"error_code", "message"}, body
    assert body["error_code"] == expected_code
    assert isinstance(body["message"], str) and body["message"]


def load_app(service: str):
    """Load services/<service>/main.py as an isolated module."""
    service_dir = SERVICES / service
    sys.path[:] = [p for p in sys.path if str(Path(p).resolve()) not in
                   {str(d.resolve()) for d in SERVICES.iterdir() if d.is_dir()}]
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "packages"))
    sys.path.insert(0, str(service_dir))
    for name in list(sys.modules):
        if name in ("core", "routers", "main") or name.startswith(("core.", "routers.")):
            del sys.modules[name]
    import importlib
    importlib.invalidate_caches()
    spec = importlib.util.spec_from_file_location(f"{service}_main", service_dir / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[f"{service}_main"] = module
    spec.loader.exec_module(module)
    return TestClient(module.app)


# ---------------------------------------------------------------------------
# NLP
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("service", [
    "asr-service", "nlp-service", "layout-service", "qa-service", "publish-service",
])
def test_health_contract_and_request_id_for_every_service(service):
    client = load_app(service)
    response = client.get("/health", headers={"X-Request-ID": "contract-health"})
    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == "contract-health"
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == service
    assert body["version"]


def test_blank_request_id_is_replaced():
    client = load_app("nlp-service")
    response = client.get("/health", headers={"X-Request-ID": "   "})
    assert response.headers["X-Request-ID"]
    assert response.headers["X-Request-ID"].strip()


def test_request_id_is_exposed_to_cross_origin_clients():
    response = load_app("nlp-service").get(
        "/health", headers={"Origin": "http://localhost:3000"},
    )
    exposed = {
        name.strip().lower()
        for name in response.headers.get("Access-Control-Expose-Headers", "").split(",")
    }
    assert "x-request-id" in exposed


def test_fixed_public_routes_are_preserved_for_every_service():
    expected = {
        "asr-service": {"/health", "/v1/asr/transcribe"},
        "nlp-service": {"/health", "/v1/nlp/extract"},
        "layout-service": {"/health", "/v1/layout/generate", "/v1/layout/scrape"},
        "qa-service": {"/health", "/v1/qa/run"},
        "publish-service": {"/health", "/v1/publish"},
    }
    for service, fixed_paths in expected.items():
        paths = set(load_app(service).app.openapi()["paths"])
        assert paths == fixed_paths, service
        for path in fixed_paths - {"/health"}:
            assert "post" in load_app(service).app.openapi()["paths"][path]


@pytest.mark.parametrize("service,path,request_kwargs", [
    ("asr-service", "/v1/asr/transcribe", {}),
    ("nlp-service", "/v1/nlp/extract", {"content": "{\"prompt\": 42}", "headers": {"Content-Type": "application/json"}}),
    ("layout-service", "/v1/layout/generate", {"json": {}}),
    ("qa-service", "/v1/qa/run", {"json": {"html": 42}}),
    ("publish-service", "/v1/publish", {"json": {}}),
])
def test_request_validation_uses_shared_error_envelope(service, path, request_kwargs):
    response = load_app(service).post(path, **request_kwargs)
    assert response.status_code == 422
    assert_error_envelope(response, "REQUEST_VALIDATION_ERROR")


@pytest.mark.parametrize("status_code,error_code", [
    (413, "REQUEST_TOO_LARGE"),
    (502, "BAD_GATEWAY"),
    (503, "SERVICE_UNAVAILABLE"),
    (504, "GATEWAY_TIMEOUT"),
])
def test_http_fallbacks_use_standard_error_codes(status_code, error_code):
    from fastapi import HTTPException

    app = create_app("contract-test", "1.0.0")

    @app.get("/fallback")
    async def fallback():
        raise HTTPException(status_code=status_code)

    response = TestClient(app).get("/fallback")
    assert response.status_code == status_code
    assert_error_envelope(response, error_code)


def test_unknown_route_uses_shared_error_envelope():
    response = load_app("nlp-service").get("/v1/does-not-exist")
    assert response.status_code == 404
    assert_error_envelope(response, "NOT_FOUND")


def test_unhandled_error_uses_shared_error_envelope_and_request_id():
    app = create_app("contract-test", "1.0.0")

    @app.get("/boom")
    async def boom():
        raise RuntimeError("must not leak")

    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.get("/boom", headers={"X-Request-ID": "req-500"})

    assert response.status_code == 500
    assert response.headers["X-Request-ID"] == "req-500"
    assert_error_envelope(response, "INTERNAL_ERROR")
    assert "must not leak" not in response.text


def test_body_cap_error_uses_shared_envelope_and_request_id():
    response = load_app("asr-service").post(
        "/v1/asr/transcribe",
        content=b"x",
        headers={
            "Content-Length": str(26 * 1024 * 1024),
            "Origin": "http://localhost:3000",
            "X-Request-ID": "req-413",
        },
    )
    assert response.status_code == 413
    assert response.headers["X-Request-ID"] == "req-413"
    assert response.headers["Access-Control-Allow-Origin"] == "http://localhost:3000"
    assert "X-Request-ID" in response.headers["Access-Control-Expose-Headers"]
    assert_error_envelope(response, "REQUEST_TOO_LARGE")


def test_rate_limit_error_uses_shared_envelope_and_request_id():
    client = load_app("layout-service")
    for _ in range(5):
        response = client.post("/v1/layout/scrape", json={})
        assert response.status_code != 429
    response = client.post(
        "/v1/layout/scrape", json={}, headers={"X-Request-ID": "req-429"},
    )
    assert response.status_code == 429
    assert response.headers["X-Request-ID"] == "req-429"
    assert response.headers["Retry-After"] == "60"
    assert_error_envelope(response, "RATE_LIMITED")

def test_nlp_health_shape():
    client = load_app("nlp-service")
    body = client.get("/health").json()
    assert body["status"] == "ok"
    assert body["service"] == "nlp-service"
    assert body["groq_api"] in ("live", "heuristic-fallback")


def test_nlp_empty_prompt_is_400_empty_prompt():
    client = load_app("nlp-service")
    r = client.post("/v1/nlp/extract", json={"prompt": ""})
    assert r.status_code == 400
    assert_error_envelope(r, "EMPTY_PROMPT")


@pytest.mark.parametrize("payload", [
    {},
    {"prompt": None},
    {"prompt": "   "},
    {"transcript": "\t\n"},
])
def test_nlp_missing_or_blank_input_is_400_empty_prompt(payload):
    client = load_app("nlp-service")
    response = client.post("/v1/nlp/extract", json=payload)
    assert response.status_code == 400
    assert_error_envelope(response, "EMPTY_PROMPT")


def test_nlp_prompt_over_limit_is_422_prompt_too_long():
    client = load_app("nlp-service")
    response = client.post("/v1/nlp/extract", json={"prompt": "x" * 4001})
    assert response.status_code == 422
    assert_error_envelope(response, "PROMPT_TOO_LONG")


def test_nlp_accepts_transcript_for_backward_compatibility():
    client = load_app("nlp-service")
    r = client.post("/v1/nlp/extract", json={
        "transcript": "Bakery named Crust and Crumb, sourdough 180"
    })
    assert r.status_code == 200
    assert r.json()["storefront_spec"]["shop_name"]


def test_nlp_rejects_both_prompt_sources():
    client = load_app("nlp-service")
    response = client.post("/v1/nlp/extract", json={
        "prompt": "Tea shop",
        "transcript": "Tea shop",
    })
    assert response.status_code == 400
    assert_error_envelope(response, "AMBIGUOUS_PROMPT")


def test_nlp_optional_fields_default_and_unused_shop_id_does_not_change_response(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = load_app("nlp-service")
    prompt = "Bakery named Crust and Crumb, sourdough 180"
    baseline = client.post("/v1/nlp/extract", json={"prompt": prompt})
    optional = client.post("/v1/nlp/extract", json={
        "prompt": prompt,
        "language": None,
        "shop_id": "compatibility-only-shop-id",
    })
    assert baseline.status_code == 200
    assert optional.status_code == 200
    assert optional.json() == baseline.json()
    assert "shop_id" not in optional.json()
    assert "shop_id" not in optional.json()["storefront_spec"]


def test_nlp_invalid_fields_are_nonempty_and_structured(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = load_app("nlp-service")
    r = client.post("/v1/nlp/extract", json={"prompt": "a shop"})
    assert r.status_code == 200
    body = r.json()
    assert body["is_valid"] is False
    assert isinstance(body["invalid_fields"], list)
    assert body["invalid_fields"]
    for item in body["invalid_fields"]:
        assert set(item) == {"field", "reason"}
        assert isinstance(item["field"], str) and item["field"]
        assert isinstance(item["reason"], str) and item["reason"]


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------

def test_layout_generate_shape():
    client = load_app("layout-service")
    r = client.post("/v1/layout/generate", json={
        "shop_name": "Contract Shop",
        "category": "food",
        "products": [{"name": "Tea", "price": 20}],
        "contact": {"whatsapp": "9876543210"},
    })
    assert r.status_code == 200
    body = r.json()
    assert set(body) == {"template_id", "html"}
    assert body["template_id"] == "food"
    assert r.headers["X-Storefront-Version"]
    assert r.headers["Content-Language"] == "en"
    assert r.headers["Vary"] == "Accept-Language"


def test_layout_unknown_category_is_422():
    client = load_app("layout-service")
    r = client.post("/v1/layout/generate", json={
        "shop_name": "X", "category": "not-a-category", "products": [],
    })
    assert r.status_code == 422


# ---------------------------------------------------------------------------
# QA
# ---------------------------------------------------------------------------

def test_qa_invalid_request_is_400():
    client = load_app("qa-service")
    r = client.post("/v1/qa/run", json={})
    assert r.status_code == 400
    assert r.json()["error_code"] == "QA_INVALID_REQUEST"


def test_qa_missing_version_is_404():
    client = load_app("qa-service")
    r = client.post("/v1/qa/run", json={"version_id": "no-such-fixture"})
    assert r.status_code == 404
    assert r.json()["error_code"] == "QA_VERSION_NOT_FOUND"


def test_qa_traversal_is_400():
    client = load_app("qa-service")
    r = client.post("/v1/qa/run", json={"version_id": "../../etc/passwd"})
    assert r.status_code == 400
    assert r.json()["error_code"] == "QA_INVALID_REQUEST"


@pytest.mark.parametrize("version_id", [
    "", "..", "a/b", "a\\b", "a b", "%2e%2e", "-leading", "a" * 65,
])
def test_qa_invalid_version_ids_are_400(version_id):
    client = load_app("qa-service")
    response = client.post("/v1/qa/run", json={"version_id": version_id})
    assert response.status_code == 400
    assert_error_envelope(response, "QA_INVALID_REQUEST")


def test_qa_non_string_version_id_uses_validation_envelope():
    client = load_app("qa-service")
    response = client.post("/v1/qa/run", json={"version_id": 42})
    assert response.status_code == 422
    assert_error_envelope(response, "REQUEST_VALIDATION_ERROR")


def test_qa_report_has_pass_rule_and_repair_fields():
    client = load_app("qa-service")
    r = client.post("/v1/qa/run", json={"html": "<html><body><main><h1>x</h1></main></body></html>"})
    # QA needs a browser; if it cannot run, it must say so, never fabricate a pass.
    if r.status_code == 200:
        report = r.json()["qa_report"]
        assert report["pass_rule"] == "no-critical"
        assert "critical_violations" in report
        assert "repaired_html" in r.json()
    else:
        assert r.status_code >= 500


# ---------------------------------------------------------------------------
# Publish
# ---------------------------------------------------------------------------

def test_publish_missing_bundle_is_404_or_gated(monkeypatch):
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    monkeypatch.setenv("ENV", "dev")
    client = load_app("publish-service")
    r = client.post("/v1/publish", json={"version_id": "nonexistent-version-12345"})
    assert r.status_code in (404, 409, 503)
    assert set(r.json()) == {"error_code", "message"}


def test_publish_traversal_is_rejected(monkeypatch):
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    monkeypatch.setenv("ENV", "dev")
    client = load_app("publish-service")
    r = client.post("/v1/publish", json={"version_id": "../secrets"})
    assert r.status_code == 400
    assert_error_envelope(r, "PUBLISH_INVALID_REQUEST")


@pytest.mark.parametrize("version_id", [
    "", "..", "a/b", "a\\b", "a b", "%2e%2e", "-leading", "a" * 65,
])
def test_publish_invalid_version_ids_are_400(monkeypatch, version_id):
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    monkeypatch.setenv("ENV", "dev")
    client = load_app("publish-service")
    response = client.post("/v1/publish", json={"version_id": version_id})
    assert response.status_code == 400
    assert_error_envelope(response, "PUBLISH_INVALID_REQUEST")


def test_publish_non_string_version_id_uses_validation_envelope(monkeypatch):
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    monkeypatch.setenv("ENV", "dev")
    client = load_app("publish-service")
    response = client.post("/v1/publish", json={"version_id": 42})
    assert response.status_code == 422
    assert_error_envelope(response, "REQUEST_VALIDATION_ERROR")


def test_publish_auth_failure_uses_shared_error_envelope(monkeypatch):
    monkeypatch.setenv("INTERNAL_API_KEY", "contract-secret")
    monkeypatch.setenv("ENV", "dev")
    response = load_app("publish-service").post(
        "/v1/publish", json={"version_id": "fixture-good"},
    )
    assert response.status_code == 401
    assert_error_envelope(response, "UNAUTHORIZED")
