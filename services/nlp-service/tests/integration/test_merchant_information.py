"""Phase 2 (STAB-03 to STAB-06): merchant information.

Covers exact price parsing, complete product associations, separated contact
and location fields, hours/closures and mocked model correction scenarios.
All tests run offline in deterministic fallback or through a fake Groq client.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest
from fastapi.testclient import TestClient
from groq import APITimeoutError, RateLimitError

SERVICE = Path(__file__).resolve().parents[2]
ROOT = Path(__file__).resolve().parents[4]
for p in (str(SERVICE), str(ROOT), str(ROOT / "packages")):
    if p not in sys.path:
        sys.path.insert(0, p)

if "core" in sys.modules:
    del sys.modules["core"]

import core.schema_builder as schema_builder  # noqa: E402


def _load_app():
    spec = importlib.util.spec_from_file_location("nlp_main_phase2", SERVICE / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["nlp_main_phase2"] = module
    spec.loader.exec_module(module)
    return TestClient(module.app)


class _FakeClient:
    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def with_options(self, **_kwargs):
        return self

    def _create(self, **kwargs):
        self.calls += 1
        item = self.responses[min(self.calls - 1, len(self.responses) - 1)]
        if isinstance(item, BaseException):
            raise item
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=item))],
            usage=SimpleNamespace(total_tokens=10),
        )


def _catalog(items, shop="Sun Cafe", category="food", **extra):
    payload = {
        "shop_name": shop,
        "category": category,
        "products": [
            {"name": name, "price": price, "currency": currency}
            for name, price, currency in items
        ],
    }
    payload.update(extra)
    return json.dumps(payload)


async def _fallback(monkeypatch, brief, language="en"):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    return await schema_builder.extract_storefront_spec(brief, language=language)


def _catalog_of(spec):
    return [(p.name, p.price, p.currency) for p in spec.products]


# --- STAB-03: pricing -------------------------------------------------------

@pytest.mark.asyncio
@pytest.mark.parametrize("amount,expected", [
    ("₹1,250", 1250.0),
    ("Rs. 54,990", 54990.0),
    ("₹1,25,000", 125000.0),
    ("₹99.50", 99.5),
    ("₹१,२५०", 1250.0),
    ("₹0", 0.0),
])
async def test_stab03_currency_grouping_and_devanagari_amounts(monkeypatch, amount, expected):
    spec, valid, issues = await _fallback(monkeypatch, f"Shop name: Money Store. Tea {amount}.")

    assert valid and not issues
    assert spec.shop_name == "Money Store"
    assert _catalog_of(spec) == [("Tea", expected, "INR")]


@pytest.mark.asyncio
async def test_stab03_price_on_request_does_not_invent_an_amount(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Cake Studio. Custom cake price on request. Tea Rs 20.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tea", 20.0, "INR")]
    assert all("cake" not in p.name.casefold() for p in spec.products)


@pytest.mark.asyncio
async def test_stab03_discount_keeps_stated_amount_without_computing_discount(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Fashion Hub. Shirt MRP Rs 1,000, 20% off. Jeans Rs 800.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Shirt", 1000.0, "INR"), ("Jeans", 800.0, "INR")]


@pytest.mark.asyncio
async def test_stab03_price_range_is_preserved_not_reduced_to_lower_bound(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sun Cafe. Tea Rs 20-30. Coffee Rs 50.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tea", "20-30", "INR"), ("Coffee", 50.0, "INR")]


@pytest.mark.asyncio
async def test_stab03_quantity_pricing_is_preserved(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sun Cafe. Tea 2 for Rs 100. Coffee Rs 50.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tea (2 pcs)", 100.0, "INR"), ("Coffee", 50.0, "INR")]

    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Tech Hub. Model 100 for Rs 5,000.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Model 100", 5000.0, "INR")]


@pytest.mark.asyncio
@pytest.mark.parametrize("brief,expected", [
    ("Shop name: Spoken Store. Tea twenty rupees. Coffee fifty rupees.",
     [("Tea", 20.0, "INR"), ("Coffee", 50.0, "INR")]),
    ("Shop name: Spoken Store. Laptop one lakh twenty five thousand rupees.",
     [("Laptop", 125000.0, "INR")]),
    ("Shop name: Spoken Store. Tea for twenty.",
     [("Tea", 20.0, "INR")]),
])
async def test_stab03_spoken_amounts_are_parsed(monkeypatch, brief, expected):
    spec, valid, issues = await _fallback(monkeypatch, brief)

    assert valid and not issues
    assert _catalog_of(spec) == expected


@pytest.mark.asyncio
async def test_stab03_numerical_product_names_are_kept(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Number Store. Model 100 phone Rs 12,000. 2 litre bottle Rs 50.",
    )

    assert valid and not issues
    assert spec.shop_name == "Number Store"
    assert _catalog_of(spec) == [
        ("Model 100 phone", 12000.0, "INR"),
        ("2 litre bottle", 50.0, "INR"),
    ]


# --- STAB-04: catalog association ------------------------------------------

@pytest.mark.asyncio
async def test_stab04_complete_catalog_with_specs_durations_and_charges(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Specs Store. Laptop 16 GB RAM 512 GB SSD Rs 54,990. "
        "Repair 2 hours Rs 300. Delivery charge Rs 40.",
    )

    assert valid and not issues
    assert spec.category.value == "services"
    assert spec.hours == []
    assert _catalog_of(spec) == [
        ("Laptop 16 GB RAM 512 GB SSD", 54990.0, "INR"),
        ("Repair 2 hours", 300.0, "INR"),
        ("Delivery charge", 40.0, "INR"),
    ]


@pytest.mark.asyncio
async def test_stab04_shared_price_splits_each_named_product(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Shared Store. Tea and Coffee Rs 20 each.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tea", 20.0, "INR"), ("Coffee", 20.0, "INR")]

    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Shared Store. Tea, Coffee and Milk Rs 15 each.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [
        ("Tea", 15.0, "INR"),
        ("Coffee", 15.0, "INR"),
        ("Milk", 15.0, "INR"),
    ]

    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Combo Store. Bread and Butter Rs 40.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Bread and Butter", 40.0, "INR")]


@pytest.mark.asyncio
async def test_stab04_overlapping_and_repeated_products(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sun Cafe. Tea Rs 20. Ginger Tea Rs 50. Tea Rs 20.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tea", 20.0, "INR"), ("Ginger Tea", 50.0, "INR")]


@pytest.mark.asyncio
async def test_stab04_conflicting_repeated_prices_need_confirmation(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sun Cafe. Tea Rs 20. Tea Rs 30.",
    )

    assert not valid
    assert _catalog_of(spec) == [("Tea", None, "INR")]
    assert issues == [{"field": "products.0.price", "reason": "confirm conflicting prices"}]


@pytest.mark.asyncio
async def test_stab04_distinct_sizes_and_currencies(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sun Cafe. Tea 100 ml Rs 20. Tea 200 ml Rs 35. Cookie $2.50.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [
        ("Tea 100 ml", 20.0, "INR"),
        ("Tea 200 ml", 35.0, "INR"),
        ("Cookie", 2.5, "USD"),
    ]


@pytest.mark.asyncio
async def test_stab04_service_charges_and_missing_amounts(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sharma Plumbing. Tap repair Rs 300. Visit charge Rs 50. "
        "Custom work price on request.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tap repair", 300.0, "INR"), ("Visit charge", 50.0, "INR")]


@pytest.mark.asyncio
async def test_stab04_partial_correction_preserves_supported_facts(monkeypatch):
    brief = "Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50."
    first = _catalog([("Tea", 50, "INR"), ("Coffee", 50, "INR")])
    second = _catalog([("Tea", 20, "INR"), ("Coffee", 50, "INR")])
    fake = _FakeClient([first, second])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)

    assert fake.calls == 2
    assert valid and not issues
    assert spec.source == "groq"
    assert _catalog_of(spec) == [("Tea", 20.0, "INR"), ("Coffee", 50.0, "INR")]


# --- STAB-05: contact, location and hours -----------------------------------

@pytest.mark.asyncio
async def test_stab05_contact_channels_country_code_and_no_migration(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Sun Cafe. Phone +91 98765 43210. WhatsApp 9123456789. Tea Rs 20.",
    )

    assert valid and not issues
    assert spec.contact.phone == "+919876543210"
    assert spec.contact.whatsapp == "9123456789"
    assert spec.contact.email is None
    assert spec.contact.instagram is None

    spec, valid, _ = await _fallback(monkeypatch, "Shop name: Sun Cafe. Phone 9876543210. Tea Rs 20.")
    assert spec.contact.phone == "9876543210"
    assert spec.contact.whatsapp is None

    spec, valid, _ = await _fallback(monkeypatch, "Shop name: Sun Cafe. WhatsApp 9123456789. Tea Rs 20.")
    assert spec.contact.phone is None
    assert spec.contact.whatsapp == "9123456789"


@pytest.mark.asyncio
async def test_stab05_address_city_pincode_and_hours_stay_separate(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Night Store. Open 6 PM to 2 AM. Closed Monday. "
        "Phone 9876543210. WhatsApp 9123456789. City: Mumbai. "
        "Address: 5 Hill Road, Bandra West, Mumbai 400050.",
    )

    assert not valid
    assert spec.shop_name == "Night Store"
    assert spec.category.value == "services"
    assert spec.products == []
    assert spec.hours == ["6 PM to 2 AM", "Closed Monday"]
    assert spec.location.address == "5 Hill Road, Bandra West, Mumbai 400050"
    assert spec.location.city == "Mumbai"
    assert spec.location.pincode == "400050"
    assert spec.contact.phone == "9876543210"
    assert spec.contact.whatsapp == "9123456789"
    assert {"field": "products", "reason": "no priced product found"} in issues

    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Day Store. Address: 12 MG Road, Pune 411001. "
        "Open 9 AM to 9 PM. Tea Rs 20.",
    )

    assert valid and not issues
    assert _catalog_of(spec) == [("Tea", 20.0, "INR")]
    assert spec.hours == ["9 AM to 9 PM"]
    assert spec.location.address == "12 MG Road, Pune 411001"
    assert spec.location.city == "Pune"
    assert spec.location.pincode == "411001"
    assert spec.contact.phone is None
    assert spec.contact.whatsapp is None


@pytest.mark.asyncio
async def test_stab05_overnight_schedule_and_weekly_closure(monkeypatch):
    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Late Cafe. Open 6 PM to 2 AM. Closed Monday. Tea Rs 20.",
    )

    assert valid and not issues
    assert spec.hours == ["6 PM to 2 AM", "Closed Monday"]

    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Week Cafe. Open Monday to Saturday 9 AM to 9 PM. Closed Sunday. Tea Rs 20.",
    )

    assert valid and not issues
    assert spec.hours == ["Monday to Saturday 9 AM to 9 PM", "Closed Sunday"]


@pytest.mark.asyncio
async def test_stab05_missing_information_stays_absent(monkeypatch):
    spec, valid, issues = await _fallback(monkeypatch, "Shop name: Minimal Store. Tea Rs 20.")

    assert valid and not issues
    assert spec.hours == []
    assert spec.location is None
    assert spec.contact is not None
    assert all(value is None for value in spec.contact.model_dump().values())


@pytest.mark.asyncio
async def test_stab05_explicit_shop_name_and_category_boundaries(monkeypatch):
    spec, valid, issues = await _fallback(monkeypatch, "Shop name: Contact Store. Tea Rs 20.")

    assert valid and not issues
    assert spec.shop_name == "Contact Store"
    assert _catalog_of(spec) == [("Tea", 20.0, "INR")]

    spec, valid, issues = await _fallback(
        monkeypatch,
        "Shop name: Home Store. Address: 5 Hill Road. Lamp Rs 200.",
    )

    assert valid and not issues
    assert spec.category.value == "services"
    assert _catalog_of(spec) == [("Lamp", 200.0, "INR")]


# --- STAB-06: mocked model facts and fallback issues ------------------------

@pytest.mark.asyncio
async def test_stab06_swapped_invented_and_omitted_facts(monkeypatch):
    brief = "Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50."

    fake = _FakeClient([
        _catalog([("Tea", 50, "INR"), ("Coffee", 20, "INR")]),
        _catalog([("Coffee", 50, "INR"), ("Tea", 20, "INR")]),
    ])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert fake.calls == 2
    assert valid and not issues
    assert _catalog_of(spec) == [("Coffee", 50.0, "INR"), ("Tea", 20.0, "INR")]

    fake = _FakeClient([_catalog([("Tea", 20, "INR"), ("Coffee", 50, "INR"), ("Cake", 30, "INR")])])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert not valid
    assert _catalog_of(spec) == [("Tea", 20.0, "INR"), ("Coffee", 50.0, "INR")]
    assert [issue["field"] for issue in issues] == ["products"]

    fake = _FakeClient([_catalog([("Tea", 20, "INR")])])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert not valid
    assert _catalog_of(spec) == [("Tea", 20.0, "INR")]
    assert any(issue["field"] == "products" for issue in issues)

    fake = _FakeClient([_catalog([])])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert not valid
    assert spec.products == []
    assert any(issue["field"] == "products" for issue in issues)


@pytest.mark.asyncio
async def test_stab06_malformed_json_and_unsupported_category_fall_back(monkeypatch):
    brief = "Bakery named Crust and Crumb, sourdough 180"

    fake = _FakeClient(["{not valid json", "{still not valid json"])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert fake.calls == 2
    assert spec.source == "fallback"
    assert not valid
    assert issues and all(set(issue) == {"field", "reason"} for issue in issues)

    bad_category = _catalog([("Sourdough", 180, "INR")], shop="Crust and Crumb", category="toys")
    fake = _FakeClient([bad_category, bad_category])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert fake.calls == 2
    assert spec.source == "fallback"
    assert not valid
    assert issues and all(set(issue) == {"field", "reason"} for issue in issues)


@pytest.mark.asyncio
async def test_stab06_quota_and_timeout_fall_back_with_structured_issues(monkeypatch):
    brief = "Bakery named Crust and Crumb, sourdough 180"
    request = httpx.Request("POST", "https://api.groq.com/openai/v1/chat/completions")

    quota = RateLimitError("quota", response=httpx.Response(429, request=request), body=None)
    fake = _FakeClient([quota, quota])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert fake.calls == 2
    assert spec.source == "fallback"
    assert not valid
    assert any(issue["field"] == "llm" for issue in issues)
    assert all(set(issue) == {"field", "reason"} for issue in issues)

    timeout = APITimeoutError(request=request)
    fake = _FakeClient([timeout])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert fake.calls == 1
    assert spec.source == "fallback"
    assert not valid
    assert {"field": "llm", "reason": "live extraction timed out"} in issues


@pytest.mark.asyncio
async def test_stab06_invented_contact_and_location_are_cleared_with_issues(monkeypatch):
    brief = "Shop name: Sun Cafe. Phone 9876543210. City: Pune. Tea Rs 20."
    invented = _catalog(
        [("Tea", 20, "INR")],
        contact={"phone": "9876543210", "whatsapp": "9999999999"},
        location={"city": "Mumbai", "pincode": "400050"},
    )
    fake = _FakeClient([invented, invented])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)

    assert fake.calls == 2
    assert not valid
    assert spec.contact.phone == "9876543210"
    assert spec.contact.whatsapp is None
    assert spec.location.city is None
    assert spec.location.pincode is None
    fields = {issue["field"] for issue in issues}
    assert {"contact.whatsapp", "location.city", "location.pincode"} <= fields
    assert all(set(issue) == {"field", "reason"} for issue in issues)


def test_stab06_api_exposes_structured_issues_for_correction(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    client = _load_app()

    response = client.post(
        "/v1/nlp/extract",
        json={
            "prompt": "Shop name: Sun Cafe. Tea twenty rupees. Coffee fifty rupees.",
            "language": "en",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["is_valid"] is True
    assert body["invalid_fields"] == []
    assert [(p["name"], p["price"]) for p in body["storefront_spec"]["products"]] == [
        ("Tea", 20.0), ("Coffee", 50.0),
    ]

    response = client.post(
        "/v1/nlp/extract",
        json={"prompt": "A shop with no useful detail", "language": "en"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["is_valid"] is False
    assert body["invalid_fields"]
    assert all(set(issue) == {"field", "reason"} and issue["reason"] for issue in body["invalid_fields"])
    assert {"field": "shop_name", "reason": "provide the shop name"} in body["invalid_fields"]
    assert {"field": "products", "reason": "no priced product found"} in body["invalid_fields"]


