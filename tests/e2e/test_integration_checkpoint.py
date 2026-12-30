"""SID-04 — integrated service health and artifact lifecycle checkpoint.

Starts all five services as isolated uvicorn processes and verifies:
- every /health endpoint responds with the shared shape plus service fields;
- the offline text pipeline (NLP fallback -> layout) returns a UUID version
  whose generated bundle bytes equal the returned HTML;
- optionally (RUN_BROWSER_PIPELINE=1) layout -> QA -> repaired revision ->
  publish uploads the exact audited bytes with stubbed AWS;
- services never import another service directly.
"""

from __future__ import annotations

import ast
import os
import socket
import subprocess
import sys
import time
import uuid
from contextlib import ExitStack, contextmanager
from pathlib import Path

import httpx
import pytest

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ("asr-service", "nlp-service", "layout-service", "qa-service", "publish-service")

PUBLISH_WITH_STUB_AWS = """
import os
from pathlib import Path
import uvicorn
from core import s3_uploader
from main import app

class S3:
    def put_object(self, **kwargs):
        Path(os.environ['CAPTURED_UPLOAD']).write_bytes(kwargs['Body'])

class CloudFront:
    def create_invalidation(self, **kwargs):
        return {'Invalidation': {'Id': 'sid04'}}
    def get_invalidation(self, **kwargs):
        return {'Invalidation': {'Status': 'Completed'}}

s3_uploader._s3_client = S3
s3_uploader._cloudfront_client = CloudFront
uvicorn.run(app, host='127.0.0.1', port=int(os.environ['TEST_PORT']), log_level='warning')
"""


def _free_port() -> int:
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


@contextmanager
def running_service(name: str, env: dict[str, str], logs: Path, script: str | None = None):
    port = _free_port()
    url = f"http://127.0.0.1:{port}"
    command = (
        [sys.executable, "-B", "-c", script] if script else [
            sys.executable, "-B", "-m", "uvicorn", "main:app",
            "--host", "127.0.0.1", "--port", str(port), "--log-level", "warning",
        ]
    )
    with logs.open("w", encoding="utf-8") as log:
        process = subprocess.Popen(
            command, cwd=ROOT / "services" / name,
            env={**env, "TEST_PORT": str(port), "PORT": str(port)},
            stdout=log, stderr=log,
        )
        try:
            deadline = time.monotonic() + 30
            while time.monotonic() < deadline and process.poll() is None:
                try:
                    if httpx.get(f"{url}/health", timeout=1).is_success:
                        break
                except httpx.RequestError:
                    pass
                time.sleep(0.1)
            else:
                pytest.fail(
                    f"{name} did not become ready\n"
                    f"{logs.read_text(encoding='utf-8', errors='replace')}"
                )
            yield url
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=10)


def _env(tmp_path: Path) -> dict[str, str]:
    env = dict(os.environ)
    env.pop("GROQ_API_KEY", None)
    env.update(
        PYTHONPATH=str(ROOT / "packages"),
        PYTHONDONTWRITEBYTECODE="1",
        ENV="dev",
        LOG_LEVEL="WARNING",
        GROQ_API_KEY="",
        ASR_MODE="live",
        LAYOUT_BUNDLE_DIR=str(tmp_path / "generated"),
        QA_REPAIRED_BUNDLE_DIR=str(tmp_path / "repaired"),
        QA_HISTORY_PATH=str(tmp_path / "qa-history.db"),
        PUBLISH_DOMAIN="storefront.example.test",
        INTERNAL_API_KEY="",
    )
    return env


def test_all_five_health_endpoints_and_offline_text_pipeline(tmp_path):
    env = _env(tmp_path)
    with ExitStack() as stack:
        urls = {
            name: stack.enter_context(running_service(name, env, tmp_path / f"{name}.log"))
            for name in SERVICES
        }
        expected_extra = {
            "asr-service": {"mode", "groq_api"},
            "nlp-service": {"groq_api", "model"},
            "layout-service": {"templates_available", "components_available"},
            "qa-service": {"rules_loaded"},
            "publish-service": set(),
        }
        for name, url in urls.items():
            response = httpx.get(f"{url}/health", headers={"X-Request-ID": f"sid04-{name}"}, timeout=5)
            assert response.status_code == 200, response.text
            assert response.headers["X-Request-ID"] == f"sid04-{name}"
            body = response.json()
            assert body["status"] == "ok"
            assert body["service"] == name
            assert body["version"]
            assert expected_extra[name] <= set(body), body

        with httpx.Client(timeout=30) as client:
            extracted = client.post(
                f"{urls['nlp-service']}/v1/nlp/extract",
                json={"prompt": "Asha Pharmacy. Thermometer Rs 120. WhatsApp 919876543210."},
            )
            assert extracted.status_code == 200, extracted.text
            spec = extracted.json()["storefront_spec"]
            assert spec["shop_name"] == "Asha Pharmacy"

            made = client.post(
                f"{urls['layout-service']}/v1/layout/generate",
                json=spec, headers={"Accept-Language": "en"},
            )
            assert made.status_code == 200, made.text
            version = made.headers["x-storefront-version"]
            uuid.UUID(version)
            html = made.json()["html"]
            generated = tmp_path / "generated" / f"{version}.html"
            assert generated.is_file()
            assert generated.read_bytes() == html.encode("utf-8")
            assert list((tmp_path / "repaired").glob("*.html")) == []

            missing = client.post(f"{urls['publish-service']}/v1/publish", json={"version_id": "no-such-version"})
            assert missing.status_code == 404
            traversal = client.post(f"{urls['publish-service']}/v1/publish", json={"version_id": "../etc/passwd"})
            assert traversal.status_code == 400


@pytest.mark.skipif(
    os.getenv("RUN_BROWSER_PIPELINE") != "1",
    reason="set RUN_BROWSER_PIPELINE=1 with Chromium and axe-core installed",
)
def test_artifact_lifecycle_layout_qa_repair_publish(tmp_path):
    env = _env(tmp_path)
    uploaded = tmp_path / "uploaded.html"
    with ExitStack() as stack, httpx.Client(timeout=120) as client:
        layout = stack.enter_context(running_service("layout-service", env, tmp_path / "layout.log"))
        qa = stack.enter_context(running_service("qa-service", env, tmp_path / "qa.log"))
        publisher = stack.enter_context(running_service(
            "publish-service",
            {**env, "QA_URL": qa, "CAPTURED_UPLOAD": str(uploaded),
             "PUBLISH_CLOUDFRONT_DIST_ID": "TEST", "PUBLISH_S3_BUCKET": "voicefront-test",
             "PUBLISH_AWS_REGION": "ap-south-1"},
            tmp_path / "publish.log", PUBLISH_WITH_STUB_AWS,
        ))
        spec = {
            "shop_name": "Lifecycle Shop", "category": "food", "description": "Snacks",
            "products": [{"name": "Tea", "price": 20}], "hours": ["9 AM to 6 PM"],
            "location": {"city": "Pune"}, "contact": {"whatsapp": "9876543210"},
        }
        made = client.post(f"{layout}/v1/layout/generate", json=spec, headers={"Accept-Language": "en"})
        assert made.status_code == 200, made.text
        version = made.headers["x-storefront-version"]
        html = made.json()["html"]
        generated = tmp_path / "generated" / f"{version}.html"
        assert generated.is_file() and generated.read_bytes() == html.encode("utf-8")

        audited = client.post(f"{qa}/v1/qa/run", json={"version_id": version})
        assert audited.status_code == 200, audited.text
        assert audited.json()["qa_report"]["passed"], audited.text

        # A repaired revision is stored separately and never overwrites the original.
        broken_id = "repair-example"
        broken = (
            '<!doctype html><html lang="en"><head><meta name="viewport" '
            'content="width=device-width"></head><body><main><h1>Tea shop</h1>'
            '<p>Tea Rs 20</p></main></body></html>'
        )
        (tmp_path / "generated" / f"{broken_id}.html").write_bytes(broken.encode("utf-8"))
        repaired = client.post(
            f"{qa}/v1/qa/run", json={"version_id": broken_id, "auto_repair": True},
        )
        assert repaired.status_code == 200, repaired.text
        repaired_version = repaired.headers["x-storefront-version"]
        assert repaired_version and repaired_version != broken_id
        assert (tmp_path / "generated" / f"{broken_id}.html").read_bytes() == broken.encode("utf-8")
        repaired_path = tmp_path / "repaired" / f"{repaired_version}.html"
        assert repaired_path.is_file()
        assert repaired_path.read_bytes() == repaired.json()["repaired_html"].encode("utf-8")

        published = client.post(f"{publisher}/v1/publish", json={"version_id": version})
        assert published.status_code == 200, published.text
        assert published.json()["live_url"].endswith(f"/storefronts/{version}/index.html")
        assert uploaded.read_bytes() == html.encode("utf-8")

        published_repaired = client.post(
            f"{publisher}/v1/publish", json={"version_id": repaired_version},
        )
        assert published_repaired.status_code == 200, published_repaired.text
        assert uploaded.read_bytes() == repaired_path.read_bytes()


def test_services_do_not_import_each_other():
    """I-A6: cross-service communication is HTTP only."""
    service_names = {name.replace("-", "_") for name in SERVICES} | set(SERVICES)
    violations = []
    for service in SERVICES:
        service_dir = ROOT / "services" / service
        for path in service_dir.rglob("*.py"):
            if "__pycache__" in path.parts:
                continue
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    modules = [node.module or ""]
                else:
                    continue
                for module in modules:
                    root_module = module.split(".", 1)[0]
                    if root_module in service_names:
                        violations.append(
                            f"{path.relative_to(ROOT)}:{node.lineno} imports {module}"
                        )
    assert not violations, violations
