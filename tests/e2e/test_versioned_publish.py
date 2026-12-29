"""Real HTTP/browser proof for a versioned storefront. AWS clients are stubbed."""

from __future__ import annotations

import os
import runpy
import socket
import subprocess
import sys
import time
from contextlib import ExitStack, contextmanager
from pathlib import Path

import httpx
import pytest

ROOT = Path(__file__).resolve().parents[2]
pytestmark = pytest.mark.skipif(
    os.getenv("RUN_BROWSER_PIPELINE") != "1",
    reason="set RUN_BROWSER_PIPELINE=1 with Chromium and axe-core installed",
)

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
        return {'Invalidation': {'Id': 'test-invalidation'}}

    def get_invalidation(self, **kwargs):
        return {'Invalidation': {'Status': 'Completed'}}

s3_uploader._s3_client = S3
s3_uploader._cloudfront_client = CloudFront
uvicorn.run(app, host='127.0.0.1', port=int(os.environ['TEST_PORT']), log_level='warning')
"""


@contextmanager
def running_service(name: str, env: dict[str, str], logs: Path, script: str | None = None):
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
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
            env={**env, "TEST_PORT": str(port)}, stdout=log, stderr=log,
        )
        try:
            deadline = time.monotonic() + 25
            while time.monotonic() < deadline and process.poll() is None:
                try:
                    if httpx.get(f"{url}/health", timeout=1).is_success:
                        break
                except httpx.RequestError:
                    pass
                time.sleep(0.1)
            else:
                pytest.fail(f"{name} did not become ready\n{logs.read_text(encoding='utf-8', errors='replace')}")
            yield url
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=10)


def test_versioned_storefront_publish_and_repair(tmp_path):
    uploaded = tmp_path / "uploaded.html"
    env = dict(os.environ)
    env.pop("GROQ_API_KEY", None)
    env.update(
        PYTHONPATH=str(ROOT / "packages"),
        LAYOUT_BUNDLE_DIR=str(tmp_path / "generated"),
        QA_REPAIRED_BUNDLE_DIR=str(tmp_path / "repaired"),
        QA_HISTORY_PATH=str(tmp_path / "qa.db"),
        PUBLISH_DOMAIN="storefront.example.test",
        PUBLISH_CLOUDFRONT_DIST_ID="TEST",
        PUBLISH_S3_BUCKET="voicefront-test",
        PUBLISH_AWS_REGION="ap-south-1",
        CAPTURED_UPLOAD=str(uploaded),
        INTERNAL_API_KEY="test-publisher",
    )
    with ExitStack() as stack, httpx.Client(timeout=90) as client:
        qa = stack.enter_context(running_service("qa-service", env, tmp_path / "qa.log"))
        layout = stack.enter_context(running_service("layout-service", env, tmp_path / "layout.log"))
        publisher = stack.enter_context(running_service(
            "publish-service", {**env, "QA_URL": qa}, tmp_path / "publish.log", PUBLISH_WITH_STUB_AWS,
        ))
        nlp = stack.enter_context(running_service("nlp-service", env, tmp_path / "nlp.log"))
        stack.enter_context(running_service("asr-service", env, tmp_path / "asr.log"))
        prompt = "Asha Pharmacy. Thermometer Rs 120. Open 9 AM to 7 PM. WhatsApp 919876543210."
        extracted = client.post(f"{nlp}/v1/nlp/extract", json={"prompt": prompt})
        assert extracted.status_code == 200, extracted.text
        spec = extracted.json()["storefront_spec"]
        assert spec["shop_name"] == "Asha Pharmacy"
        request_headers = {"X-API-Key": "test-publisher"}
        make = client.post(f"{layout}/v1/layout/generate", json=spec, headers={"Accept-Language": "mr"})
        assert make.status_code == 200, make.text
        assert set(make.json()) == {"template_id", "html"}
        html = make.json()["html"]
        assert '<html lang="mr">' in html
        assert "औषधे" in html
        version = make.headers["x-storefront-version"]

        rejected = client.post(
            f"{publisher}/v1/publish",
            json={"version_id": "fixture-bad"}, headers=request_headers,
        )
        assert rejected.status_code == 409, rejected.text
        assert not uploaded.exists()

        audited = client.post(f"{qa}/v1/qa/run", json={"version_id": version})
        assert audited.status_code == 200, audited.text
        assert audited.json()["qa_report"]["passed"], audited.text
        published = client.post(
            f"{publisher}/v1/publish", json={"version_id": version}, headers=request_headers,
        )
        assert published.status_code == 200, published.text
        assert published.json()["live_url"].endswith(f"/storefronts/{version}/index.html")
        assert uploaded.read_bytes() == html.encode("utf-8")

        sample = tmp_path / "generated" / "repair-example.html"
        original = '<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width"></head><body><main><h1>Tea shop</h1><p>Tea ₹20</p></main></body></html>'
        sample.write_bytes(original.encode())
        for source in ("deterministic", "reused"):
            repaired = client.post(f"{qa}/v1/qa/run", json={"version_id": "repair-example", "auto_repair": True})
            assert repaired.status_code == 200, repaired.text
            report = repaired.json()["qa_report"]
            assert report["passed"]
            assert any(note["source"] == source for note in report["repair_notes"]), repaired.text
            assert "Tea ₹20" in repaired.json()["repaired_html"]
            assert repaired.headers["x-storefront-version"] != "repair-example"
        assert sample.read_bytes() == original.encode()

        unavailable = stack.enter_context(running_service(
            "publish-service", {**env, "QA_URL": "http://127.0.0.1:1"},
            tmp_path / "publish-unavailable.log", PUBLISH_WITH_STUB_AWS,
        ))
        uploaded.unlink()
        rejected = client.post(
            f"{unavailable}/v1/publish", json={"version_id": version}, headers=request_headers,
        )
        assert rejected.status_code == 502, rejected.text
        assert not uploaded.exists()


def test_localized_template_matrix(tmp_path):
    from playwright.sync_api import sync_playwright

    detector = runpy.run_path(str(ROOT / "services/qa-service/core/detect_engine.py"))
    rules = detector["load_rules"]()
    env = dict(os.environ, PYTHONPATH=str(ROOT / "packages"), LAYOUT_BUNDLE_DIR=str(tmp_path / "matrix"))
    categories = ("food", "apparel", "electronics", "pharmacy", "services")
    names = {"en": "Shanti Store", "hi": "शांति की दुकान", "mr": "शांतीचे दुकान"}
    checks = []
    with (
        running_service("layout-service", env, tmp_path / "matrix.log") as url,
        sync_playwright() as playwright,
        httpx.Client(timeout=20) as client,
    ):
        channel = os.getenv("QA_CHROMIUM_CHANNEL")
        browser = playwright.chromium.launch(channel=channel) if channel else playwright.chromium.launch()
        try:
            for locale, name in names.items():
                for category in categories:
                    response = client.post(
                        f"{url}/v1/layout/generate",
                        headers={"Accept-Language": locale},
                        json={
                            "shop_name": name, "category": category,
                            "description": name, "products": [{"name": "Tea 250 g", "price": 27.5}],
                            "hours": ["9 AM – 6 PM"], "location": {"city": "Pune"},
                            "contact": {"whatsapp": "9876543210"},
                        },
                    )
                    response.raise_for_status()
                    html = response.json()["html"]
                    for width in detector["DEFAULT_VIEWPORT_WIDTHS"]:
                        page = browser.new_page(viewport={"width": width, "height": 900})
                        console_errors = []
                        page.on("pageerror", lambda exc: console_errors.append(str(exc)))
                        page.set_content(html)
                        assert page.locator("html").get_attribute("lang") == locale
                        assert page.get_by_role("heading", level=1).text_content().strip() == name
                        assert page.get_by_text("₹27.50", exact=True).count() == 1
                        assert page.locator('a[href="https://wa.me/919876543210"]').count() == 1
                        assert page.locator("#hours").inner_text().endswith("9 AM – 6 PM")
                        assert "Pune" in page.locator("#contact").inner_text()
                        findings = detector["_run_axe"](page, rules) + detector["_run_custom_checks"](page, rules, console_errors)
                        for finding in findings:
                            if finding["severity"] == "critical":
                                checks.append((locale, category, width, finding["rule_id"]))
                        page.close()
        finally:
            browser.close()
    assert not checks, checks
