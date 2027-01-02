#!/usr/bin/env python3
"""Run Aayush's offline voice and extraction regression in isolated processes."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTEST_FLAGS = ["-q", "--no-header", "-p", "no:cacheprovider"]


def run(label: str, cmd: list[str], cwd: Path = ROOT) -> bool:
    proc = subprocess.run(
        cmd, cwd=cwd, capture_output=True, text=True, timeout=900,
    )
    lines = (proc.stdout + proc.stderr).strip().splitlines()
    summary = lines[-1] if lines else ""
    status = "PASS" if proc.returncode == 0 else "FAIL"
    print(f"{label:24s} {status:4s} {summary}")
    if proc.returncode != 0:
        print("\n".join(lines[-30:]))
    return proc.returncode == 0


def pytest_suite(label: str, target: str, cwd: Path = ROOT) -> bool:
    return run(label, [sys.executable, "-m", "pytest", target, *PYTEST_FLAGS], cwd=cwd)


def measured_reports(tmp: Path) -> bool:
    ok = True

    benchmark = tmp / "benchmark.json"
    ok = run(
        "benchmark",
        [sys.executable, str(ROOT / "scripts/benchmark_voice_pipeline.py"), "--output", str(benchmark)],
    ) and ok
    if benchmark.exists():
        data = json.loads(benchmark.read_text(encoding="utf-8"))
        print(
            "  benchmark:"
            f" mode={data['mode']} gold={data['gold']['sample_count']}"
            f" multilingual={data['multilingual']['sample_count']}"
            f" partitions={data['multilingual'].get('by_partition')}"
            f" counts={data.get('execution_counts')}"
            f" audio={data['audio']['status']}"
        )
        ok = (
            data["mode"] == "fallback"
            and data["gold"]["sample_count"] == 10
            and data["multilingual"]["sample_count"] == 45
            and data["audio"]["status"] == "BLOCKED"
            and ok
        )

    for partition, expected in (("development", 30), ("holdout", 15)):
        output = tmp / f"evaluate-{partition}.json"
        ok = run(
            f"evaluate-{partition}",
            [
                sys.executable,
                str(ROOT / "scripts/evaluate_multilingual.py"),
                "--offline",
                "--partition",
                partition,
                "--output",
                str(output),
            ],
        ) and ok
        if output.exists():
            data = json.loads(output.read_text(encoding="utf-8"))
            cases = sum(row["cases"] for row in data["text"].values())
            usable = sum(row["usable"] for row in data["text"].values())
            modes = sorted({row["mode"] for row in data["trace"]})
            print(
                f"  evaluate-{partition}: cases={cases} usable={usable}"
                f" modes={modes} audio={data['audio_status']}"
            )
            ok = (
                cases == expected
                and usable == expected
                and modes == ["fallback"]
                and "BLOCKED" in data["audio_status"]
                and ok
            )

    latency = tmp / "latency.json"
    ok = run(
        "latency",
        [
            sys.executable,
            str(ROOT / "scripts/measure_voice_latency.py"),
            "--repetitions",
            "1",
            "--output",
            str(latency),
        ],
    ) and ok
    if latency.exists():
        data = json.loads(latency.read_text(encoding="utf-8"))
        audit = data["timeout_audit"]
        print(
            f"  latency: mode={data['mode']} audit={audit['status']}"
            f" nlp={audit['nlp']['server_seconds']}/{audit['nlp']['client_seconds']}s"
            f" asr={audit['asr']['server_seconds']}/{audit['asr']['client_seconds']}s"
        )
        ok = audit["status"] == "PASS" and ok

    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--core",
        action="store_true",
        help="Run ASR/NLP/voice-contract checks only; skip evaluation and latency reports.",
    )
    args = parser.parse_args()

    results = [
        pytest_suite("asr", "tests", ROOT / "services/asr-service"),
        pytest_suite("nlp", "tests", ROOT / "services/nlp-service"),
        pytest_suite("voice-errors", "tests/contract/test_voice_errors.py"),
        pytest_suite("voice-pipeline", "tests/contract/test_voice_pipeline.py"),
    ]
    if not args.core:
        results.extend([
            pytest_suite("asr-contract", "tests/contract/test_asr_contract.py"),
            pytest_suite("voice-latency", "tests/contract/test_voice_latency.py"),
            pytest_suite("voice-evaluation", "tests/contract/test_voice_evaluation.py"),
        ])
        with tempfile.TemporaryDirectory(prefix="voice-regression-") as tmp:
            results.append(measured_reports(Path(tmp)))

    passed = sum(results)
    print(f"\nsummary: {passed}/{len(results)} checks green")
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
