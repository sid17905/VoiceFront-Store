"""Repeated offline voice/NLP latency measurements and timeout audit.

Measures repeated NLP fallback extraction, ASR transcript normalization and
in-process NLP endpoint overhead. Live network latency is reported as BLOCKED
when no Groq key or licensed audio is available. Single-run values are never
presented as guarantees.
"""
from __future__ import annotations

import argparse
import asyncio
import importlib.util
import json
import math
import os
import platform
import re
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for path in (
    str(ROOT / "packages"),
    str(ROOT / "services/nlp-service"),
    str(ROOT / "services/asr-service"),
):
    if path not in sys.path:
        sys.path.insert(0, path)

MULTILINGUAL = ROOT / "data/seed/storefront_specs/multilingual.json"
BACKEND = ROOT / "voicefront/lib/services/voicefront_backend_service.dart"
LOCALES = ("en", "hi", "mr")
NORMALIZATION_SAMPLES = (
    "कीमत ₹२९९ और Rs. ४५",
    "INR १,२५० / rupees ५०",
    "Rs. 299 only",
)


def stats_ms(values: list[float]) -> dict:
    ordered = sorted(values)
    p95_index = max(0, min(len(ordered) - 1, math.ceil(0.95 * len(ordered)) - 1))
    return {
        "runs": len(ordered),
        "min_ms": round(ordered[0], 4),
        "median_ms": round(statistics.median(ordered), 4),
        "p95_ms": round(ordered[p95_index], 4),
        "max_ms": round(ordered[-1], 4),
    }


def parse_client_timeouts() -> dict:
    """Follow the Flutter calls and reject unknown timeout expressions."""
    text = BACKEND.read_text(encoding="utf-8")
    source = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.DOTALL)
    members = re.split(r"^[ \t]*static\s+", source, flags=re.MULTILINE)

    def method(name: str) -> str:
        matches = [m for m in members if re.match(rf"Future<[^()\n]+>\s+{name}\s*\(", m)]
        if len(matches) != 1:
            raise RuntimeError(f"could not identify Flutter method {name}")
        return matches[0]

    def seconds(body: str, prefix: str, suffix: str) -> int:
        duration = r"(?:const\s+)?Duration\s*\(\s*seconds\s*:\s*(\d+)\s*,?\s*\)"
        values = re.findall(prefix + duration + suffix, body)
        if len(values) != 1:
            raise RuntimeError("could not resolve a unique Flutter client timeout")
        return int(values[0])

    post = method("_post")
    extract = method("extractStorefront")
    if not (
        re.search(r"\.timeout\s*\(\s*timeout\s*\)", method("_send"))
        and re.search(r"\b_send\s*\(\s*request\s*,\s*timeout\s*,?\s*\)", post)
        and re.search(r"\b_post\s*\(\s*8002\s*,\s*['\"]/v1/nlp/extract['\"]", extract)
    ):
        raise RuntimeError("could not trace Flutter client timeout forwarding")

    asr_seconds = seconds(method("transcribe"), r"\b_send\s*\(\s*request\s*,\s*", r"\s*,?\s*\)")
    if re.search(r"\btimeout\s*:", extract):
        nlp_seconds = seconds(extract, r"\btimeout\s*:\s*", r"\s*[,)]")
    else:
        nlp_seconds = seconds(post, r"\bDuration\s+timeout\s*=\s*", r"\s*[,}]")
    return {
        "source": BACKEND.relative_to(ROOT).as_posix(),
        "nlp_client_seconds": nlp_seconds,
        "asr_client_seconds": asr_seconds,
    }


async def measure_direct(cases: list[dict], repetitions: int) -> dict:
    from core.schema_builder import extract_storefront_spec

    timings = {locale: [] for locale in LOCALES}
    for _ in range(repetitions):
        for case in cases:
            start = time.perf_counter_ns()
            await extract_storefront_spec(case["brief"], language=case["locale"])
            timings[case["locale"]].append((time.perf_counter_ns() - start) / 1_000_000)
    return {locale: stats_ms(timings[locale]) for locale in LOCALES}


def measure_normalization(repetitions: int) -> dict:
    from core.normalize import normalize_transcript

    timings = []
    for _ in range(repetitions):
        for sample in NORMALIZATION_SAMPLES:
            start = time.perf_counter_ns()
            normalize_transcript(sample)
            timings.append((time.perf_counter_ns() - start) / 1_000_000)
    return stats_ms(timings)


def measure_endpoint(cases: list[dict], repetitions: int) -> dict:
    from fastapi.testclient import TestClient

    spec = importlib.util.spec_from_file_location(
        "nlp_latency_main", ROOT / "services/nlp-service/main.py",
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["nlp_latency_main"] = module
    spec.loader.exec_module(module)
    client = TestClient(module.app)

    timings = {locale: [] for locale in LOCALES}
    for locale in LOCALES:
        locale_cases = [case for case in cases if case["locale"] == locale]
        for index in range(repetitions):
            case = locale_cases[index % len(locale_cases)]
            start = time.perf_counter_ns()
            response = client.post(
                "/v1/nlp/extract",
                headers={"X-Forwarded-For": f"latency-{locale}-{index}"},
                json={"prompt": case["brief"], "language": locale},
            )
            response.raise_for_status()
            timings[locale].append((time.perf_counter_ns() - start) / 1_000_000)
    return {locale: stats_ms(timings[locale]) for locale in LOCALES}


async def run(args: argparse.Namespace) -> dict:
    has_key = bool(os.environ.get("GROQ_API_KEY", "").strip())
    os.environ.pop("GROQ_API_KEY", None)

    from core.schema_builder import EXTRACTION_TIMEOUT_SECONDS
    from core.whisper_engine import (
        LIVE_CALL_TIMEOUT_SECONDS,
        TRANSCRIPTION_TIMEOUT_SECONDS,
    )

    client_timeouts = parse_client_timeouts()
    cases = json.loads(MULTILINGUAL.read_text(encoding="utf-8"))
    direct = await measure_direct(cases, args.repetitions)
    normalization = measure_normalization(args.repetitions)
    endpoint = measure_endpoint(cases, args.repetitions)

    audit = {
        "nlp": {
            "server_seconds": EXTRACTION_TIMEOUT_SECONDS,
            "client_seconds": client_timeouts["nlp_client_seconds"],
            "client_exceeds_server": client_timeouts["nlp_client_seconds"] > EXTRACTION_TIMEOUT_SECONDS,
        },
        "asr": {
            "upstream_call_seconds": LIVE_CALL_TIMEOUT_SECONDS,
            "server_seconds": TRANSCRIPTION_TIMEOUT_SECONDS,
            "client_seconds": client_timeouts["asr_client_seconds"],
            "client_exceeds_server": client_timeouts["asr_client_seconds"] > TRANSCRIPTION_TIMEOUT_SECONDS,
        },
        "client_timeout_source": client_timeouts["source"],
    }
    audit["status"] = (
        "PASS"
        if audit["nlp"]["client_exceeds_server"] and audit["asr"]["client_exceeds_server"]
        else "FAIL"
    )

    if has_key:
        live_status = "NOT_RUN"
        live_reason = "Offline measurement intentionally ran fallback; live network latency was not measured."
    else:
        live_status = "BLOCKED"
        live_reason = "No GROQ_API_KEY configured (B-005); live ASR/NLP latency cannot be measured."

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "platform": platform.platform(),
            "python": platform.python_version(),
        },
        "mode": "fallback",
        "repetitions": args.repetitions,
        "direct_extraction": direct,
        "normalization": normalization,
        "in_process_endpoint": endpoint,
        "timeout_audit": audit,
        "live_path": {
            "status": live_status,
            "reason": live_reason,
            "groq_key_configured": has_key,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions", type=int, default=30)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.repetitions < 1:
        raise SystemExit("--repetitions must be positive")
    payload = asyncio.run(run(args))
    rendered = json.dumps(payload, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)
    if payload["timeout_audit"]["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
