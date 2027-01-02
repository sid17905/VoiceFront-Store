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


@pytest.mark.asyncio
@pytest.mark.parametrize("brief,expected", [
    ("Rahul Electronics in Pune sells Headphones Rs 3,499 and Laptop Rs 54,990.",
     [("Headphones", 3499), ("Laptop", 54990)]),
    ("Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50.",
     [("Tea", 20), ("Coffee", 50)]),
    ("Pune Electronics sells Camera ₹1,25,000 and Cable Rs. 1,250.50.",
     [("Camera", 125000), ("Cable", 1250.50)]),
    ("सूरज कैफे। चाय ₹९९.५० और कॉफी ₹१,२५०।",
     [("चाय", 99.50), ("कॉफी", 1250)]),
    ("Sun Cafe sells Tea 100 ml for Rs 20 and Tea 200 ml for Rs 35.",
     [("Tea 100 ml", 20), ("Tea 200 ml", 35)]),
    ("Pune Bakery. Bread 120, Cake ₹1,300, Bread 120, Sample ₹0.",
     [("Bread", 120), ("Cake", 1300), ("Sample", 0)]),
])
async def test_fallback_exact_catalog(monkeypatch, brief, expected):
    """BUG-001 and BUG-002: assert every named offer, including multiplicity."""
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    spec, valid, issues = await extract_storefront_spec(brief)

    assert spec.source == "fallback"
    assert valid and not issues
    assert [(p.name, p.price, p.currency) for p in spec.products] == [
        (name, price, "INR") for name, price in expected
    ]


@pytest.mark.asyncio
@pytest.mark.parametrize("amount", ["Rs 3,49", "₹1,25,00", "₹12.345"])
async def test_fallback_does_not_accept_a_price_prefix(monkeypatch, amount):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    spec, valid, issues = await extract_storefront_spec(f"Sun Cafe sells Tea for {amount}.")

    assert not valid
    assert not spec.products
    assert any(issue["field"] == "products" for issue in issues)


@pytest.mark.asyncio
async def test_repeated_item_with_conflicting_prices_needs_confirmation(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    spec, valid, issues = await extract_storefront_spec(
        "Sun Cafe sells Tea for Rs 20, Coffee for Rs 50 and Tea for Rs 30."
    )

    assert not valid
    assert [(p.name, p.price) for p in spec.products] == [("Tea", None), ("Coffee", 50)]
    assert issues == [{"field": "products.0.price", "reason": "confirm conflicting prices"}]


@pytest.mark.asyncio
@pytest.mark.parametrize("locale,shop,sale,repair", [
    ("en", "Ravi Textiles", "Cotton shirts", "Shirt repair"),
    ("hi", "रवि वस्त्र", "कपड़े", "कपड़ों की मरम्मत"),
    ("mr", "रवी वस्त्र", "कपडे", "कपड्यांची दुरुस्ती"),
])
async def test_clothing_sales_and_repairs_have_distinct_categories(monkeypatch, locale, shop, sale, repair):
    """BUG-004: a clothing reference alone must not override a repair service."""
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    for item, category in [(sale, "apparel"), (repair, "services")]:
        spec, valid, issues = await extract_storefront_spec(f"{shop}. {item} ₹545.", language=locale)

        assert valid and not issues
        assert spec.shop_name == shop
        assert spec.category.value == category
        assert [(p.name, p.price, p.currency) for p in spec.products] == [(item, 545, "INR")]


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
