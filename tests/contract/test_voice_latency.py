"""AAY-10: the offline audit must measure the timeouts used by Flutter."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/measure_voice_latency.py"


def test_voice_latency_against_current_client(tmp_path):
    output = tmp_path / "latency.json"
    subprocess.run(
        [sys.executable, str(SCRIPT), "--repetitions", "1", "--output", str(output)],
        cwd=ROOT, check=True, timeout=60,
    )
    report = json.loads(output.read_text(encoding="utf-8"))
    assert report["mode"] == "fallback"
    for locale in ("en", "hi", "mr"):
        assert report["direct_extraction"][locale]["runs"] == 15
        assert report["in_process_endpoint"][locale]["runs"] == 1
    audit = report["timeout_audit"]
    assert audit["status"] == "PASS"
    assert audit["asr"]["client_seconds"] == 50
    assert audit["nlp"]["client_seconds"] == 30
    for service in ("asr", "nlp"):
        assert audit[service]["client_seconds"] > audit[service]["server_seconds"]


@pytest.fixture
def client_source(tmp_path, monkeypatch):
    # Keep the benchmark's service import paths local to the test.
    monkeypatch.setattr(sys, "path", sys.path.copy())
    from scripts import measure_voice_latency as latency

    backend = tmp_path / latency.BACKEND.name
    text = latency.BACKEND.read_text(encoding="utf-8")
    monkeypatch.setattr(latency, "ROOT", tmp_path)
    monkeypatch.setattr(latency, "BACKEND", backend)
    return latency, text


def test_timeout_audit_respects_nlp_override_and_multiline_asr(client_source):
    latency, text = client_source
    text = text.replace("}, requestId),", "}, requestId, timeout: const Duration(seconds: 37)),")
    text = text.replace("_send(request, const Duration(seconds: 50))",
                        "_send(\n request,\n const Duration(seconds: 54),\n)")
    latency.BACKEND.write_text(text, encoding="utf-8")

    values = latency.parse_client_timeouts()
    assert values["nlp_client_seconds"] == 37
    assert values["asr_client_seconds"] == 54


@pytest.mark.parametrize("seconds", [30, 50])
def test_timeout_audit_rejects_unrecognized_duration(client_source, seconds):
    latency, text = client_source
    text = text.replace(f"const Duration(seconds: {seconds})", "unknownTimeout")
    latency.BACKEND.write_text(text, encoding="utf-8")

    with pytest.raises(RuntimeError, match="timeout"):
        latency.parse_client_timeouts()
