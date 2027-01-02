"""SID-10-FLUTTER: exercise the registered F1 commands without requiring an SDK."""
import subprocess
from unittest.mock import patch

import pytest

from scripts import verify_step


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
