"""Evaluate typed briefs and optional licensed speech clips.

Runs over HTTP against running services by default, or offline in deterministic
fallback mode with --offline. Audio/WER is measured only when a licensed
manifest and live ASR are available.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import statistics
import sys
import time
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import httpx

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data/seed/storefront_specs/multilingual.json"
LOCALES = ("en", "hi", "mr")


def normalized(value: object) -> str:
    digits = "".join(
        str(unicodedata.decimal(c)) if c.isdecimal() else c
        for c in str(value or "")
    )
    return " ".join(digits.casefold().split())


def load_cases(partition: str) -> list[dict]:
    cases = json.loads(FIXTURES.read_text(encoding="utf-8"))
    selected = [case for case in cases if case["partition"] == partition]
    if not selected:
        raise ValueError(f"no multilingual fixtures found for partition {partition!r}")
    return selected


def _trace_row(case: dict, result: dict, elapsed_ms: float, request_id: str) -> dict:
    spec = result["storefront_spec"]
    expect = case["expected"]
    products = {
        (
            normalized(item.get("name")),
            normalized(item.get("price")).removesuffix(".0"),
            item.get("currency"),
        )
        for item in spec["products"]
    }
    checks = {
        "shop": normalized(spec["shop_name"]) == normalized(expect["shop_name"]),
        "category": spec["category"] == expect["category"],
        "catalog": products == {
            (normalized(expect["name"]), str(expect["price"]), expect["currency"])
        },
        "city": normalized((spec.get("location") or {}).get("city")) == normalized(expect["city"]),
        "hours": [normalized(hour) for hour in spec["hours"]] == [normalized(expect["hours"])],
        "contact": not any((spec.get("contact") or {}).values()),
    }
    return {
        "case": case["id"],
        "request_id": request_id,
        "locale": case["locale"],
        "stage": "nlp",
        "mode": spec.get("source") or "unknown",
        "ms": round(elapsed_ms, 3),
        "checks": checks,
        "usable": all(checks.values()) and result["is_valid"],
    }


def measure_text(client: httpx.Client, url: str, partition: str) -> list[dict]:
    trace = []
    for case in load_cases(partition):
        request_id = str(uuid4())
        start = time.perf_counter_ns()
        response = client.post(
            f"{url}/v1/nlp/extract",
            headers={"X-Request-ID": request_id},
            json={"prompt": case["brief"], "language": case["locale"]},
        )
        response.raise_for_status()
        elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
        trace.append(_trace_row(case, response.json(), elapsed_ms, request_id))
    return trace


async def _measure_text_offline_async(cases: list[dict]) -> list[dict]:
    for path in (str(ROOT / "packages"), str(ROOT / "services/nlp-service")):
        if path not in sys.path:
            sys.path.insert(0, path)
    from core.schema_builder import extract_storefront_spec

    trace = []
    for case in cases:
        request_id = str(uuid4())
        start = time.perf_counter_ns()
        spec, is_valid, invalid = await extract_storefront_spec(
            case["brief"], language=case["locale"],
        )
        elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
        result = {
            "storefront_spec": spec.model_dump(mode="json"),
            "is_valid": is_valid,
            "invalid_fields": invalid,
        }
        trace.append(_trace_row(case, result, elapsed_ms, request_id))
    return trace


def measure_text_offline(partition: str) -> list[dict]:
    cases = load_cases(partition)
    saved_key = os.environ.pop("GROQ_API_KEY", None)
    try:
        return asyncio.run(_measure_text_offline_async(cases))
    finally:
        if saved_key is not None:
            os.environ["GROQ_API_KEY"] = saved_key


def measure_audio(client: httpx.Client, url: str, manifest: Path) -> dict:
    if not manifest.exists():
        raise ValueError(f"audio manifest not found: {manifest}")
    try:
        from jiwer import wer
    except ImportError as exc:
        raise RuntimeError(
            "jiwer is required for audio evaluation; install jiwer before running WER"
        ) from exc

    groups = defaultdict(list)
    for row in json.loads(manifest.read_text(encoding="utf-8")):
        groups[row["locale"]].append(row)
    if any(len(groups[locale]) < 20 for locale in LOCALES):
        raise ValueError("Provide at least 20 annotated clips per language.")

    scores = {}
    for locale in LOCALES:
        references, hypotheses, exact = [], [], 0
        for row in groups[locale]:
            file = manifest.parent / row["file"]
            if not file.exists():
                raise ValueError(f"audio clip not found: {file}")
            response = client.post(
                f"{url}/v1/asr/transcribe",
                data={"language": locale},
                files={
                    "audio_file": (
                        file.name,
                        file.read_bytes(),
                        row.get("media_type", "audio/wav"),
                    )
                },
            )
            response.raise_for_status()
            result = response.json()
            if result["mode"] != "live":
                raise ValueError("Audio evaluation requires live ASR.")
            hypothesis = normalized(result["transcript"])
            references.append(normalized(row["reference"]))
            hypotheses.append(hypothesis)
            exact += all(
                normalized(term) in hypothesis for term in row["required_terms"]
            )
            if row is not groups[locale][-1] or locale != LOCALES[-1]:
                time.sleep(6.2)
        scores[locale] = {
            "clips": len(references),
            "wer": wer(references, hypotheses),
            "all_terms_recovered": exact,
        }
    return scores


def summarize(trace: list[dict]) -> dict:
    summaries = {}
    for locale in LOCALES:
        rows = [row for row in trace if row["locale"] == locale]
        if not rows:
            summaries[locale] = {"cases": 0, "usable": 0, "modes": [], "fields_correct": {}}
            continue
        durations = sorted(row["ms"] for row in rows)
        summaries[locale] = {
            "cases": len(rows),
            "usable": sum(row["usable"] for row in rows),
            "modes": sorted({row["mode"] for row in rows}),
            "median_ms": statistics.median(durations),
            "p95_ms": durations[(95 * len(durations) + 99) // 100 - 1],
            "fields_correct": {
                field: sum(row["checks"][field] for row in rows)
                for field in rows[0]["checks"]
            },
        }
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nlp", default="http://localhost:8002")
    parser.add_argument("--asr", default="http://localhost:8001")
    parser.add_argument("--partition", choices=("development", "holdout"), default="holdout")
    parser.add_argument("--audio-manifest", type=Path)
    parser.add_argument(
        "--offline", action="store_true",
        help="Run deterministic NLP fallback directly without an NLP server.",
    )
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    with httpx.Client(timeout=55, trust_env=False) as client:
        if args.offline:
            trace = measure_text_offline(args.partition)
        else:
            trace = measure_text(client, args.nlp, args.partition)
        if args.audio_manifest:
            audio = measure_audio(client, args.asr, args.audio_manifest)
            audio_status = "measured_live"
        else:
            audio = {}
            audio_status = "BLOCKED: no --audio-manifest supplied; WER not measured"

    summaries = summarize(trace)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "input_set": "data/seed/storefront_specs/multilingual.json",
        "partition": args.partition,
        "mode": "offline_fallback" if args.offline else "http",
        "audio_status": audio_status,
        "text": summaries,
        "audio": audio,
        "trace": trace,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "partition": args.partition,
        "mode": payload["mode"],
        "audio_status": audio_status,
        "text": summaries,
        "audio": audio,
    }, indent=2))


if __name__ == "__main__":
    main()
