"""SAR-08 - Compose graph, volume wiring and container hardening checks."""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = ROOT / "infra" / "docker" / "docker-compose.dev.yml"
EXPECTED_PORTS = {
    "asr-service": 8001,
    "nlp-service": 8002,
    "layout-service": 8003,
    "qa-service": 8004,
    "publish-service": 8005,
}
EXPECTED_DOCKERFILES = {
    name: ROOT / "services" / name / "Dockerfile" for name in EXPECTED_PORTS
}


def _compose_config() -> dict:
    standalone = shutil.which("docker-compose")
    command = [standalone] if standalone else ["docker", "compose"]
    result = subprocess.run(
        [*command, "-f", str(COMPOSE), "config"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return yaml.safe_load(result.stdout)


def _service(config: dict, name: str) -> dict:
    services = config.get("services", {})
    assert name in services, f"missing Compose service: {name}"
    return services[name]


def _volume_targets(service: dict) -> dict[str, dict]:
    return {item["target"]: item for item in service.get("volumes", [])}


@pytest.mark.parametrize(
    ("standalone", "prefix"),
    [("docker-compose", ["docker-compose"]), (None, ["docker", "compose"])],
)
def test_compose_config_selects_available_cli(standalone, prefix):
    with patch("shutil.which", return_value=standalone), patch("subprocess.run") as run:
        run.return_value = subprocess.CompletedProcess([], 0, "services: {}", "")
        assert _compose_config() == {"services": {}}
    run.assert_called_once()
    assert run.call_args.args[0] == [*prefix, "-f", str(COMPOSE), "config"]


def test_compose_config_does_not_retry_invalid_configuration():
    with patch("shutil.which", return_value="docker-compose"), patch("subprocess.run") as run:
        run.return_value = subprocess.CompletedProcess([], 1, "", "invalid configuration")
        with pytest.raises(AssertionError, match="invalid configuration"):
            _compose_config()
    run.assert_called_once()


def test_compose_has_all_five_services_on_fixed_ports():
    config = _compose_config()
    assert set(config["services"]) == set(EXPECTED_PORTS)
    for name, port in EXPECTED_PORTS.items():
        ports = _service(config, name)["ports"]
        assert ports == [{"mode": "ingress", "target": port, "published": str(port), "protocol": "tcp"}]


def test_compose_healthchecks_match_each_service_port():
    config = _compose_config()
    for name, port in EXPECTED_PORTS.items():
        healthcheck = _service(config, name).get("healthcheck", {})
        command = " ".join(str(part) for part in healthcheck.get("test", []))
        assert f"localhost:{port}/health" in command


def test_compose_bundle_volumes_align_with_runtime_env_paths():
    config = _compose_config()
    layout = _service(config, "layout-service")
    qa = _service(config, "qa-service")
    publish = _service(config, "publish-service")

    assert layout["environment"]["LAYOUT_BUNDLE_DIR"] == "/app/runtime/generated"
    assert qa["environment"]["LAYOUT_BUNDLE_DIR"] == "/app/runtime/generated"
    assert qa["environment"]["QA_REPAIRED_BUNDLE_DIR"] == "/app/runtime/repaired"
    assert publish["environment"]["LAYOUT_BUNDLE_DIR"] == "/app/runtime/generated"
    assert publish["environment"]["QA_REPAIRED_BUNDLE_DIR"] == "/app/runtime/repaired"
    assert qa["environment"]["QA_HISTORY_PATH"] == "/app/runtime/qa/history.db"

    layout_volumes = _volume_targets(layout)
    qa_volumes = _volume_targets(qa)
    publish_volumes = _volume_targets(publish)
    assert layout_volumes["/app/runtime/generated"]["type"] == "volume"
    assert qa_volumes["/app/runtime/generated"].get("read_only") is True
    assert qa_volumes["/app/runtime/repaired"]["type"] == "volume"
    assert qa_volumes["/app/runtime/qa"]["type"] == "volume"
    assert publish_volumes["/app/runtime/generated"].get("read_only") is True
    assert publish_volumes["/app/runtime/repaired"].get("read_only") is True


def test_compose_publish_has_explicit_qa_dependency_and_secret_wiring():
    config = _compose_config()
    publish = _service(config, "publish-service")
    assert publish["depends_on"]["qa-service"]["condition"] == "service_healthy"
    assert publish["environment"]["QA_URL"] == "http://qa-service:8004"
    assert publish["environment"]["PUBLISH_AWS_REGION"] == "ap-south-1"
    for key in ("PUBLISH_DOMAIN", "PUBLISH_S3_BUCKET", "PUBLISH_CLOUDFRONT_DIST_ID"):
        assert key in publish["environment"]
        assert publish["environment"][key] == ""
    for service in config["services"].values():
        assert "GROQ_API_KEY" not in service.get("environment", {}) or service["environment"]["GROQ_API_KEY"] == ""


@pytest.mark.parametrize("name", sorted(EXPECTED_PORTS))
def test_dockerfiles_run_as_non_root_and_use_matching_health_port(name):
    dockerfile = EXPECTED_DOCKERFILES[name].read_text(encoding="utf-8")
    assert re.search(r"^USER\s+appuser$", dockerfile, re.MULTILINE), name
    assert re.search(r"useradd\s+--create-home\s+--uid\s+10001\s+appuser", dockerfile), name
    assert f"EXPOSE {EXPECTED_PORTS[name]}" in dockerfile
    assert f"localhost:{EXPECTED_PORTS[name]}/health" in dockerfile
    assert "http.server" not in dockerfile
    assert "CMD [\"uvicorn\", \"main:app\"" in dockerfile


def test_qa_image_installs_playwright_browser_and_axe_asset():
    dockerfile = EXPECTED_DOCKERFILES["qa-service"].read_text(encoding="utf-8")
    assert "mcr.microsoft.com/playwright/python:v1.47.0" in dockerfile
    assert "axe-core@4.14.0" in dockerfile
    assert "QA_AXE_CORE_PATH=/opt/voicefront/node_modules/axe-core/axe.min.js" in dockerfile


def test_docker_daemon_availability_is_explicit():
    result = subprocess.run(["docker", "info"], cwd=ROOT, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        pytest.skip(
            "Docker daemon unavailable; Compose config and static hardening verified; "
            "record B-014 honestly and run build/runtime on a Docker-capable host"
        )
    assert "Server Version" in result.stdout
