"""Evaluate typed briefs and optional licensed speech clips against running services."""
import argparse
import json
import statistics
import time
import unicodedata
from collections import defaultdict
from pathlib import Path
from uuid import uuid4

import httpx

FIXTURES = Path(__file__).resolve().parents[1] / "data/seed/storefront_specs/multilingual.json"


def normalized(value: object) -> str:
    digits = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in str(value or ""))
    return " ".join(digits.casefold().split())


def measure_text(client: httpx.Client, url: str, partition: str) -> list[dict]:
    trace = []
    for case in json.loads(FIXTURES.read_text(encoding="utf-8")):
        if case["partition"] != partition:
            continue
        request_id = str(uuid4())
        start = time.monotonic()
        response = client.post(
            f"{url}/v1/nlp/extract", headers={"X-Request-ID": request_id},
            json={"prompt": case["brief"], "language": case["locale"]},
        )
        response.raise_for_status()
        result = response.json()
        spec = result["storefront_spec"]
        expect = case["expected"]
        products = {
            (normalized(item.get("name")), normalized(item.get("price")).removesuffix(".0"), item.get("currency"))
            for item in spec["products"]
        }
        checks = {
            "shop": normalized(spec["shop_name"]) == normalized(expect["shop_name"]),
            "category": spec["category"] == expect["category"],
            "catalog": products == {(normalized(expect["name"]), str(expect["price"]), expect["currency"])},
            "city": normalized((spec.get("location") or {}).get("city")) == normalized(expect["city"]),
            "hours": [normalized(hour) for hour in spec["hours"]] == [normalized(expect["hours"])],
            "contact": not any((spec.get("contact") or {}).values()),
        }
        trace.append({
            "case": case["id"], "request_id": request_id, "locale": case["locale"],
            "stage": "nlp", "mode": spec.get("source") or "unknown",
            "ms": round((time.monotonic() - start) * 1000, 1),
            "checks": checks, "usable": all(checks.values()) and result["is_valid"],
        })
    return trace


def measure_audio(client: httpx.Client, url: str, manifest: Path) -> dict:
    from jiwer import wer

    groups = defaultdict(list)
    for row in json.loads(manifest.read_text(encoding="utf-8")):
        groups[row["locale"]].append(row)
    if any(len(groups[locale]) < 20 for locale in ("en", "hi", "mr")):
        raise ValueError("Provide at least 20 annotated clips per language.")
    scores = {}
    for locale in ("en", "hi", "mr"):
        references, hypotheses, exact = [], [], 0
        for row in groups[locale]:
            file = manifest.parent / row["file"]
            response = client.post(
                f"{url}/v1/asr/transcribe", data={"language": locale},
                files={"audio_file": (file.name, file.read_bytes(), row.get("media_type", "audio/wav"))},
            )
            response.raise_for_status()
            result = response.json()
            if result["mode"] != "live":
                raise ValueError("Audio evaluation requires live ASR.")
            hypothesis = normalized(result["transcript"])
            references.append(normalized(row["reference"]))
            hypotheses.append(hypothesis)
            exact += all(normalized(term) in hypothesis for term in row["required_terms"])
            # The live ASR service permits ten requests per minute.
            if row is not groups[locale][-1] or locale != "mr":
                time.sleep(6.2)
        scores[locale] = {"clips": len(references), "wer": wer(references, hypotheses), "all_terms_recovered": exact}
    return scores


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nlp", default="http://localhost:8002")
    parser.add_argument("--asr", default="http://localhost:8001")
    parser.add_argument("--partition", choices=("development", "holdout"), default="holdout")
    parser.add_argument("--audio-manifest", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    with httpx.Client(timeout=55, trust_env=False) as client:
        trace = measure_text(client, args.nlp, args.partition)
        audio = measure_audio(client, args.asr, args.audio_manifest) if args.audio_manifest else {}
    summaries = {}
    for locale in ("en", "hi", "mr"):
        rows = [row for row in trace if row["locale"] == locale]
        durations = sorted(row["ms"] for row in rows)
        summaries[locale] = {
            "cases": len(rows), "usable": sum(row["usable"] for row in rows),
            "modes": sorted({row["mode"] for row in rows}),
            "median_ms": statistics.median(durations),
            "p95_ms": durations[(95 * len(durations) + 99) // 100 - 1],
            "fields_correct": {field: sum(row["checks"][field] for row in rows) for field in rows[0]["checks"]},
        }
    args.output.write_text(json.dumps({"text": summaries, "audio": audio, "trace": trace}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"text": summaries, "audio": audio}, indent=2))


if __name__ == "__main__":
    main()
