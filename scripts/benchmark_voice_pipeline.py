"""Offline benchmark for deterministic NLP fallback and multilingual fixtures.

Reports mode, sample sizes and measured metrics. Audio/WER is intentionally
marked BLOCKED unless licensed clips and live Groq access are supplied; this
script never fabricates WER.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import platform
import re
import statistics
import sys
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for path in (str(ROOT / "packages"), str(ROOT / "services/nlp-service")):
    if path not in sys.path:
        sys.path.insert(0, path)

GOLD = ROOT / "data/seed/storefront_specs/gold/prompts.json"
MULTILINGUAL = ROOT / "data/seed/storefront_specs/multilingual.json"
LOCALES = ("en", "hi", "mr")


def norm_gold(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (value or "").lower()).strip()


def norm_price(value) -> float | None:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    digits = re.sub(r"[^0-9.]", "", str(value))
    try:
        return float(digits)
    except ValueError:
        return None


def normalized(value: object) -> str:
    digits = "".join(
        str(unicodedata.decimal(c)) if c.isdecimal() else c
        for c in str(value or "")
    )
    return " ".join(digits.casefold().split())


def score_gold(spec, expected: dict) -> dict:
    products = {norm_gold(p.name): norm_price(p.price) for p in spec.products}
    wanted = [(norm_gold(name), float(price)) for name, price in expected["products"]]
    matched = 0
    price_ok = 0
    for name, price in wanted:
        hits = [key for key in products if name in key or key in name]
        if hits:
            matched += 1
            if any(products[h] is not None and abs(products[h] - price) < 0.01 for h in hits):
                price_ok += 1
    return {
        "shop_ok": norm_gold(spec.shop_name) == norm_gold(expected["shop_name"]),
        "category_ok": spec.category.value == expected["category"],
        "product_recall": (matched / len(wanted)) if wanted else 1.0,
        "price_agreement": (price_ok / len(wanted)) if wanted else 1.0,
    }


def score_multilingual(spec_data: dict, expected: dict) -> dict:
    products = {
        (
            normalized(item.get("name")),
            normalized(item.get("price")).removesuffix(".0"),
            item.get("currency"),
        )
        for item in spec_data["products"]
    }
    return {
        "shop": normalized(spec_data["shop_name"]) == normalized(expected["shop_name"]),
        "category": spec_data["category"] == expected["category"],
        "catalog": products == {
            (normalized(expected["name"]), str(expected["price"]), expected["currency"])
        },
        "city": normalized((spec_data.get("location") or {}).get("city")) == normalized(expected["city"]),
        "hours": [normalized(hour) for hour in spec_data["hours"]] == [normalized(expected["hours"])],
        "contact": not any((spec_data.get("contact") or {}).values()),
    }


def summarize_ms(values: list[float]) -> dict:
    ordered = sorted(values)
    p95_index = min(len(ordered) - 1, (95 * len(ordered) + 99) // 100 - 1)
    return {
        "median_ms": round(statistics.median(ordered), 3),
        "p95_ms": round(ordered[p95_index], 3),
    }


async def run(args: argparse.Namespace) -> dict:
    from core.schema_builder import extract_storefront_spec

    has_key = bool(os.environ.get("GROQ_API_KEY", "").strip())
    os.environ.pop("GROQ_API_KEY", None)

    gold_cases = json.loads(GOLD.read_text(encoding="utf-8"))
    gold_results = []
    gold_timings = []
    for case in gold_cases:
        start = time.perf_counter_ns()
        spec, valid, invalid = await extract_storefront_spec(case["prompt"])
        gold_timings.append((time.perf_counter_ns() - start) / 1_000_000)
        row = score_gold(spec, case["expected"])
        row["valid"] = valid
        row["invalid"] = invalid
        gold_results.append(row)

    gold_n = len(gold_results)
    gold_summary = {
        "sample_count": gold_n,
        "schema_validity": round(sum(row["valid"] for row in gold_results) / gold_n, 3),
        "shop_name_accuracy": round(sum(row["shop_ok"] for row in gold_results) / gold_n, 3),
        "category_accuracy": round(sum(row["category_ok"] for row in gold_results) / gold_n, 3),
        "product_recall": round(sum(row["product_recall"] for row in gold_results) / gold_n, 3),
        "price_agreement": round(sum(row["price_agreement"] for row in gold_results) / gold_n, 3),
    }
    gold_summary.update(summarize_ms(gold_timings))

    multi_cases = json.loads(MULTILINGUAL.read_text(encoding="utf-8"))
    multi_summary = {}
    total_usable = 0
    for locale in LOCALES:
        rows = []
        timings = []
        for case in [item for item in multi_cases if item["locale"] == locale]:
            start = time.perf_counter_ns()
            spec, valid, invalid = await extract_storefront_spec(
                case["brief"], language=case["locale"],
            )
            timings.append((time.perf_counter_ns() - start) / 1_000_000)
            checks = score_multilingual(spec.model_dump(mode="json"), case["expected"])
            rows.append({
                "case": case["id"],
                "usable": all(checks.values()) and valid,
                "checks": checks,
                "valid": valid,
                "invalid": invalid,
            })
        usable = sum(row["usable"] for row in rows)
        total_usable += usable
        entry = {
            "sample_count": len(rows),
            "usable": usable,
            "modes": ["fallback"],
            "fields_correct": {
                field: sum(row["checks"][field] for row in rows)
                for field in rows[0]["checks"]
            } if rows else {},
        }
        entry.update(summarize_ms(timings))
        multi_summary[locale] = entry

    partition_counts = {
        partition: sum(1 for case in multi_cases if case.get("partition") == partition)
        for partition in ("development", "holdout")
    }
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "platform": platform.platform(),
            "python": platform.python_version(),
        },
        "mode": "fallback",
        "execution_counts": {
            "text_fallback": len(gold_cases) + len(multi_cases),
            "text_live": 0,
            "audio_live": 0,
            "audio_simulator": 0,
        },
        "gold": gold_summary,
        "multilingual": {
            "sample_count": len(multi_cases),
            "usable": total_usable,
            "by_partition": partition_counts,
            "by_locale": multi_summary,
        },
        "audio": {
            "status": "BLOCKED",
            "reason": (
                "No licensed audio clips and no live Groq quota/key were supplied "
                "(B-005); WER was not measured."
            ),
        },
        "live_path": {
            "groq_key_configured": has_key,
            "status": "NOT_RUN_OFFLINE_BENCHMARK",
            "reason": "This benchmark deliberately forces deterministic fallback; live extraction is not measured.",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = asyncio.run(run(args))
    rendered = json.dumps(payload, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
