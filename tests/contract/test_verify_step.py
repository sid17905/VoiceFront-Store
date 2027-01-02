"""Offline regression tests for SID-10-FLUTTER and SID-10-PROOFS."""
import json
import subprocess
import sys
from unittest.mock import patch

import pytest

from scripts import record_baseline, verify_step


@pytest.mark.parametrize("analyzer_exit, expected", [(0, "green"), (1, "red")])
def test_windows_flutter_probe_and_analyzer_use_installed_launcher(analyzer_exit, expected):
    spec = verify_step.load()["F1"]
    launcher = r"C:\Flutter SDK\bin\flutter.bat"
    with (
        patch("sys.platform", "win32"),
        patch("shutil.which", return_value=launcher),
        patch("subprocess.run") as run,
        patch.object(verify_step, "save_state") as save,
    ):
        run.side_effect = [
            subprocess.CompletedProcess([], 0, "Flutter", ""),
            subprocess.CompletedProcess([], analyzer_exit, "analysis", ""),
        ]
        assert verify_step.verify("F1", spec) == analyzer_exit

    assert [call.args[0] for call in run.call_args_list] == [
        [launcher, "--version"],
        [launcher, "analyze", "--no-pub", "--fatal-infos", "voicefront"],
    ]
    assert spec == verify_step.load()["F1"]
    save.assert_called_once_with("F1", expected, "analysis")


@pytest.mark.parametrize("platform, command", [("linux", "flutter"), ("win32", "python")])
def test_other_commands_keep_their_original_executable(platform, command):
    with patch("sys.platform", platform), patch("shutil.which") as which, patch("subprocess.run") as run:
        verify_step.run([command, "--version"])
    which.assert_not_called()
    assert run.call_args.args[0] == [command, "--version"]


class TestProofIntegrity:
    @pytest.mark.parametrize(
        "status, child_exit, missing, expected",
        [
            ("pass", 0, False, 0),
            ("fail", 3, False, 1),
            ("empty", 5, False, 1),
            ("unavailable", 2, False, 1),
            ("absent", None, False, 1),
            ("pass", 3, False, 1),
            ("pass", 0, True, 1),
        ],
    )
    def test_baseline_records_all_suites_and_propagates_failures(
        self, tmp_path, monkeypatch, status, child_exit, missing, expected
    ):
        output = tmp_path / "baseline.json"
        monkeypatch.setattr(record_baseline, "ROOT", tmp_path)
        monkeypatch.setattr(record_baseline, "OUT", output)
        monkeypatch.setattr(record_baseline, "SUITES", [("first", tmp_path, "."), ("last", tmp_path, ".")])
        monkeypatch.setattr(record_baseline, "probe", lambda name: not (missing and name == "pytest"))
        first = {"status": status}
        if child_exit is not None:
            first["exit_code"] = child_exit
        last = {"status": "pass", "exit_code": 0, "summary": "1 passed, 1 skipped"}
        with patch.object(record_baseline, "run_suite", side_effect=[first, last]):
            assert record_baseline.main() == expected

        report = json.loads(output.read_text(encoding="utf-8"))
        assert report["missing_dependencies"] == (["pytest"] if missing else [])
        assert report["suites"] == {"first": first, "last": last}

    def test_probe_and_proof_use_active_python_without_mutating_registry(self, tmp_path, monkeypatch):
        monkeypatch.setattr(verify_step, "STATE", tmp_path / "state.json")
        spec = {"skip_if": ["python", "--version"], "cmd": ["python", "-c", "print(42)"]}
        with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, "42", "")) as run:
            assert verify_step.verify("PY", spec) == 0
        assert [call.args[0] for call in run.call_args_list] == [
            [sys.executable, "--version"],
            [sys.executable, "-c", "print(42)"],
        ]
        assert spec == {"skip_if": ["python", "--version"], "cmd": ["python", "-c", "print(42)"]}

    @pytest.mark.parametrize("optional, status, expected", [(True, "skip", 0), (False, "red", 1)])
    def test_missing_launcher_only_skips_a_prerequisite(self, tmp_path, monkeypatch, optional, status, expected):
        state = tmp_path / "state.json"
        monkeypatch.setattr(verify_step, "STATE", state)
        spec = {"cmd": ["required-tool"]}
        if optional:
            spec["skip_if"] = ["optional-tool", "--version"]
        with patch("subprocess.run", side_effect=FileNotFoundError) as run:
            assert verify_step.verify("TOOL", spec) == expected
        assert run.call_count == 1
        result = json.loads(state.read_text(encoding="utf-8"))["TOOL"]
        assert result["status"] == status
        assert ("optional-tool" if optional else "required-tool") in result["proof"]

    @pytest.mark.parametrize("include_failure", [False, True])
    def test_summary_keeps_skips_distinct_from_success(self, tmp_path, monkeypatch, capsys, include_failure):
        state = tmp_path / "state.json"
        monkeypatch.setattr(verify_step, "STATE", state)
        passed = ["python", "-c", "print('ok')"]
        failed = ["python", "-c", "raise SystemExit(3)"]
        steps = {"OK": {"cmd": passed}, "OFF": {"skip_if": failed, "cmd": failed}}
        expected = {"OK": "green", "OFF": "skip"}
        if include_failure:
            steps["BAD"] = {"cmd": failed}
            expected["BAD"] = "red"
        monkeypatch.setattr(verify_step, "load", lambda: steps)
        monkeypatch.setattr(sys, "argv", ["verify_step.py", "--all"])
        assert verify_step.main() == int(include_failure)
        assert f"summary: {expected}" in capsys.readouterr().out
        saved = json.loads(state.read_text(encoding="utf-8"))
        assert {k: v["status"] for k, v in saved.items()} == expected
