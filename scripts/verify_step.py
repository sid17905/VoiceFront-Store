#!/usr/bin/env python3
"""verify_step.py — run a step's proof and report GREEN / RED / SKIP honestly.

Usage:
    python scripts/verify_step.py --list
    python scripts/verify_step.py S1
    python scripts/verify_step.py --all

Exit codes: 0 = green (or skipped), 1 = red, 2 = unknown step.
"""
from __future__ import annotations

import argparse
import json
import shlex
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from .record_baseline import run_pytest
else:
    from record_baseline import run_pytest

ROOT = Path(__file__).resolve().parents[1]
PROOFS = ROOT / "docs" / "proofs.json"
STATE = ROOT / "docs" / "state.json"

GREEN, RED, SKIP = "\033[32mGREEN\033[0m", "\033[31mRED\033[0m", "\033[33mSKIP\033[0m"


def load() -> dict:
    return json.loads(PROOFS.read_text(encoding="utf-8"))["steps"]


def save_state(step: str, status: str, output: str) -> None:
    state = {}
    if STATE.exists():
        try:
            state = json.loads(STATE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            state = {}
    state[step] = {
        "status": status,
        "proof": output.strip()[-1200:],
        "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    STATE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def proof_command(cmd: list[str]) -> list[str]:
    """Run registry Python commands in the same environment as the verifier."""
    return [sys.executable, *cmd[1:]] if cmd[0] == "python" else cmd


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    # On Windows, CreateProcess does not expand PATHEXT to find flutter.bat.
    if sys.platform == "win32" and cmd[0] == "flutter":
        cmd = [shutil.which("flutter") or cmd[0], *cmd[1:]]
    try:
        return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=1800, check=False)
    except FileNotFoundError:
        # Only an optional prerequisite probe may turn this into a skip.
        return subprocess.CompletedProcess(cmd, 127, "", f"Command not found: {cmd[0]}")


def verify_status(step: str, spec: dict) -> str:
    title = spec.get("title", "")
    print(f"\n=== {step} — {title}")

    skip_if = spec.get("skip_if")
    if skip_if:
        probe = run(proof_command(skip_if))
        if probe.returncode != 0:
            message = f"prerequisite missing: {shlex.join(skip_if)}"
            lines = (probe.stderr or probe.stdout or "").strip().splitlines()
            reason = lines[-1] if lines else "no output"
            print(f"  {SKIP} {message}")
            print(f"  reason: {reason}")
            save_state(step, "skip", f"{message}\n{reason}")
            return "skip"

    cmd = proof_command(spec["cmd"])
    print(f"  $ {shlex.join(cmd)}")
    if cmd[:3] == [sys.executable, "-m", "pytest"]:
        proc, outcome = run_pytest(cmd, ROOT, timeout=1800)
    else:
        proc = run(cmd)
        outcome = "pass" if proc.returncode == 0 else "fail"
    tail = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode == 0 and outcome != "pass":
        tail += f"\nRequired pytest evidence missing or invalid ({outcome})"
    print("\n".join("  " + line for line in tail.strip().splitlines()[-15:]))
    if outcome == "pass":
        print(f"  {GREEN}")
        save_state(step, "green", tail)
        return "green"
    print(f"  {RED} ({outcome}, child exit {proc.returncode})")
    save_state(step, "red", tail)
    return "red"


def verify(step: str, spec: dict) -> int:
    return int(verify_status(step, spec) == "red")


def git_clean() -> int:
    proc = run(["git", "status", "--porcelain", "--untracked-files=normal"])
    if proc.returncode != 0:
        print(f"  git status failed (exit {proc.returncode})")
        return 1
    out = proc.stdout
    if out.strip():
        print("  working tree is not clean:")
        print("\n".join("  " + l for l in out.strip().splitlines()[:40]))
        return 1
    print("  working tree clean")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("step", nargs="?")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--git-clean", action="store_true")
    args = ap.parse_args()

    if args.git_clean:
        return git_clean()

    steps = load()
    if args.list:
        for key, spec in steps.items():
            print(f"{key:5s} {spec.get('title','')}")
        return 0
    if args.all:
        results = {k: verify_status(k, v) for k, v in steps.items()}
        print("\nsummary:", results)
        return int("red" in results.values())
    if not args.step:
        ap.print_help()
        return 2
    if args.step not in steps:
        print(f"unknown step {args.step}; run --list")
        return 2
    return verify(args.step, steps[args.step])


if __name__ == "__main__":
    sys.exit(main())
