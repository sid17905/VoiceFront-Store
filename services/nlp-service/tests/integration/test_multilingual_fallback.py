"""AAY-06: multilingual fallback extraction and Hindi services regression."""
from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path

import pytest

SERVICE = Path(__file__).resolve().parents[2]
ROOT = Path(__file__).resolve().parents[4]
for path in (str(SERVICE), str(ROOT), str(ROOT / "packages")):
    if path not in sys.path:
        sys.path.insert(0, path)

if "core" in sys.modules:
    del sys.modules["core"]

from core.schema_builder import extract_storefront_spec  # noqa: E402

FIXTURES = ROOT / "data/seed/storefront_specs/multilingual.json"


def normalized(value: object) -> str:
    digits = "".join(
        str(unicodedata.decimal(c)) if c.isdecimal() else c
        for c in str(value or "")
    )
    return " ".join(digits.casefold().split())


def checks_for(spec_data: dict, expected: dict) -> dict:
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


@pytest.mark.asyncio
async def test_all_multilingual_fixtures_use_fallback_and_are_usable(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    cases = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert len(cases) == 45

    failures = []
    for case in cases:
        spec, is_valid, invalid = await extract_storefront_spec(
            case["brief"], language=case["locale"],
        )
        data = spec.model_dump(mode="json")
        checks = checks_for(data, case["expected"])
        if not is_valid or not all(checks.values()):
            failures.append({
                "case": case["id"],
                "valid": is_valid,
                "invalid": invalid,
                "checks": checks,
                "spec": data,
            })

    assert not failures, failures


@pytest.mark.asyncio
async def test_hindi_tailoring_brief_is_services_not_apparel(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    cases = json.loads(FIXTURES.read_text(encoding="utf-8"))
    case = next(item for item in cases if item["id"] == "hi-services-2")

    spec, is_valid, invalid = await extract_storefront_spec(
        case["brief"], language="hi",
    )

    assert spec.category.value == "services"
    assert is_valid is True
    assert invalid == []
    assert checks_for(spec.model_dump(mode="json"), case["expected"]) == {
        "shop": True,
        "category": True,
        "catalog": True,
        "city": True,
        "hours": True,
        "contact": True,
    }
