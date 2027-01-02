"""AAY-10 checks for the actual Flutter speech and extraction deadlines."""
from __future__ import annotations

import json
import sys

import pytest


@pytest.fixture
def latency(monkeypatch):
    # The standalone measurement script prepends service directories on import.
    monkeypatch.setattr(sys, "path", sys.path.copy())
    from scripts import measure_voice_latency

    return measure_voice_latency


def test_current_flutter_timeouts(latency):
    assert latency.parse_client_timeouts() == {
        "source": "voicefront/lib/services/voicefront_backend_service.dart",
        "asr_client_seconds": 50,
        "nlp_client_seconds": 30,
    }


@pytest.fixture
def backend(latency, monkeypatch, tmp_path):
    source = latency.BACKEND.read_text(encoding="utf-8")
    monkeypatch.setattr(latency, "ROOT", tmp_path)
    monkeypatch.setattr(latency, "BACKEND", tmp_path / "client.dart")
    return source


def test_latency_tracks_the_two_calls_instead_of_unrelated_durations(latency, backend):
    source = backend.replace("seconds: 50", "seconds: 57").replace("seconds: 30", "seconds: 32")
    source = source.replace("_send(request, const Duration(seconds: 57))",
                            "_send(\n request, const Duration(seconds: 57),\n)")
    latency.BACKEND.write_text(
        "static Future<void> other() { _send(request, const Duration(seconds: 88)); }\n"
        "// })().timeout(const Duration(seconds: 99))\n" + source,
        encoding="utf-8",
    )
    result = latency.parse_client_timeouts()
    assert result["asr_client_seconds"] == 57
    assert result["nlp_client_seconds"] == 32


def test_latency_respects_an_explicit_nlp_override(latency, backend):
    source = backend.replace("}, requestId),", "}, requestId, timeout: const Duration(seconds: 40)),")
    latency.BACKEND.write_text(source, encoding="utf-8")
    assert latency.parse_client_timeouts()["nlp_client_seconds"] == 40


@pytest.mark.parametrize(
    "old, new",
    [
        ("const Duration(seconds: 50)", "speechDeadline"),
        ("const Duration(seconds: 30)", "defaultDeadline"),
        (".timeout(timeout)", ".timeout(someOtherDeadline)"),
        ("_send(request, timeout)", "_send(request, someOtherDeadline)"),
        ("}, requestId),", "}, requestId, timeout: extractDeadline),"),
    ],
)
def test_latency_rejects_unresolved_deadlines(latency, backend, old, new):
    assert old in backend
    latency.BACKEND.write_text(backend.replace(old, new), encoding="utf-8")
    with pytest.raises(RuntimeError, match="Flutter"):
        latency.parse_client_timeouts()


def test_failed_audit_keeps_its_report_and_returns_nonzero(latency, monkeypatch, tmp_path):
    async def failed_measurement(_args):
        return {"timeout_audit": {"status": "FAIL"}}

    report = tmp_path / "report.json"
    monkeypatch.setattr(latency, "run", failed_measurement)
    monkeypatch.setattr(sys, "argv", ["measure_voice_latency.py", "--output", str(report)])
    with pytest.raises(SystemExit) as exc:
        latency.main()
    assert exc.value.code == 1
    assert json.loads(report.read_text(encoding="utf-8"))["timeout_audit"]["status"] == "FAIL"
