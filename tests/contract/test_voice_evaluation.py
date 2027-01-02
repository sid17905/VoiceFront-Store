"""AAY-07 / Phase 1: evaluation provenance and honest offline counts."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
EVALUATOR = ROOT / "scripts" / "evaluate_multilingual.py"
BENCHMARK = ROOT / "scripts" / "benchmark_voice_pipeline.py"
FIXTURES = ROOT / "data" / "seed" / "storefront_specs" / "multilingual.json"
GOLD = ROOT / "data" / "seed" / "storefront_specs" / "gold" / "prompts.json"
LOCALES = ("en", "hi", "mr")


def _run_json(script: Path, *args: str, env: dict[str, str] | None = None) -> dict:
    proc = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=True,
    )
    assert proc.stdout.strip()
    return json.loads(proc.stdout)


def test_fixture_provenance_counts_are_frozen():
    cases = json.loads(FIXTURES.read_text(encoding="utf-8"))
    gold = json.loads(GOLD.read_text(encoding="utf-8"))

    assert len(cases) == 45
    assert len(gold) == 10
    assert len({case["id"] for case in cases}) == len(cases)
    assert Counter(case["partition"] for case in cases) == {
        "development": 30,
        "holdout": 15,
    }
    assert Counter(case["locale"] for case in cases) == {
        "en": 15,
        "hi": 15,
        "mr": 15,
    }
    for locale in LOCALES:
        rows = [case for case in cases if case["locale"] == locale]
        assert Counter(case["partition"] for case in rows) == {
            "development": 10,
            "holdout": 5,
        }
    assert {case["expected"]["category"] for case in cases} == {
        "food", "apparel", "electronics", "pharmacy", "services",
    }
    for case in cases:
        assert set(case) >= {"id", "locale", "partition", "brief", "expected"}
        assert set(case["expected"]) >= {
            "shop_name", "category", "name", "price", "currency", "city", "hours",
        }
        assert case["expected"]["currency"] == "INR"


@pytest.mark.parametrize("partition,total,per_locale", [
    ("development", 30, 10),
    ("holdout", 15, 5),
])
def test_offline_evaluator_reports_actual_mode_and_counts(tmp_path, partition, total, per_locale):
    output = tmp_path / f"{partition}.json"
    _run_json(EVALUATOR, "--offline", "--partition", partition, "--output", str(output))
    report = json.loads(output.read_text(encoding="utf-8"))

    assert report["input_set"] == "data/seed/storefront_specs/multilingual.json"
    assert report["partition"] == partition
    assert report["mode"] == "offline_fallback"
    assert report["audio"] == {}
    assert "BLOCKED" in report["audio_status"]
    assert "WER" in report["audio_status"]
    assert sum(report["text"][locale]["cases"] for locale in LOCALES) == total
    for locale in LOCALES:
        row = report["text"][locale]
        assert row["cases"] == per_locale
        assert row["usable"] == per_locale
        assert row["modes"] == ["fallback"]
        assert row["fields_correct"] == {
            "shop": per_locale,
            "category": per_locale,
            "catalog": per_locale,
            "city": per_locale,
            "hours": per_locale,
            "contact": per_locale,
        }
    assert len(report["trace"]) == total
    assert {row["mode"] for row in report["trace"]} == {"fallback"}


def test_benchmark_reports_per_mode_counts_and_blocked_audio(tmp_path):
    env = os.environ.copy()
    env.pop("GROQ_API_KEY", None)
    output = tmp_path / "benchmark.json"
    report = _run_json(BENCHMARK, "--output", str(output), env=env)

    assert report["mode"] == "fallback"
    assert report["gold"]["sample_count"] == 10
    assert report["multilingual"]["sample_count"] == 45
    assert report["multilingual"]["usable"] == 45
    assert report["multilingual"]["by_partition"] == {"development": 30, "holdout": 15}
    assert report["execution_counts"] == {
        "text_fallback": 55,
        "text_live": 0,
        "audio_live": 0,
        "audio_simulator": 0,
    }
    assert report["audio"]["status"] == "BLOCKED"
    assert "B-005" in report["audio"]["reason"]
    assert report["live_path"]["status"] == "NOT_RUN_OFFLINE_BENCHMARK"


def test_audio_evaluation_requires_twenty_clips_per_locale(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([
        {"locale": "en", "file": "missing.wav", "reference": "x", "required_terms": []},
    ]), encoding="utf-8")
    output = tmp_path / "audio.json"

    proc = subprocess.run(
        [
            sys.executable, str(EVALUATOR), "--offline", "--partition", "holdout",
            "--audio-manifest", str(manifest), "--output", str(output),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )

    assert proc.returncode != 0
    assert "at least 20 annotated clips per language" in (proc.stdout + proc.stderr)
