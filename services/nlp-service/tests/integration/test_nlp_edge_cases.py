"""AAY-04: NLP fallback and live-path edge cases.

These tests run offline: the live path is driven through a lightweight fake
Groq client so retries, malformed output, and upstream failures are exercised
without calling the network.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

SERVICE = Path(__file__).resolve().parents[2]
ROOT = Path(__file__).resolve().parents[4]
for p in (str(SERVICE), str(ROOT), str(ROOT / "packages")):
    if p not in sys.path:
        sys.path.insert(0, p)

if "core" in sys.modules:
    del sys.modules["core"]

import core.schema_builder as schema_builder  # noqa: E402


def _load_app():
    import importlib.util

    spec = importlib.util.spec_from_file_location("nlp_main_edge_cases", SERVICE / "main.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["nlp_main_edge_cases"] = module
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


def test_prompt_boundaries_return_documented_errors():
    client = _load_app()
    assert client.post("/v1/nlp/extract", json={"prompt": ""}).status_code == 400
    assert client.post("/v1/nlp/extract", json={"prompt": "   "}).status_code == 400
    assert client.post("/v1/nlp/extract", json={"prompt": "x" * 4001}).status_code == 422
    both = client.post("/v1/nlp/extract", json={"prompt": "Tea shop", "transcript": "Tea shop"})
    assert both.status_code == 400


@pytest.mark.asyncio
async def test_fallback_invalid_fields_have_field_and_reason(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    spec, valid, invalid = await schema_builder.extract_storefront_spec("A shop with no useful detail")

    assert spec.shop_name == "Storefront"
    assert valid is False
    assert {"field": "shop_name", "reason": "provide the shop name"} in invalid
    assert {"field": "products", "reason": "no priced product found"} in invalid
    assert all(set(item) == {"field", "reason"} for item in invalid)


@pytest.mark.asyncio
async def test_malformed_model_output_falls_back(monkeypatch):
    fake = _FakeClient(["{not valid json", "{still not json"])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)

    spec, valid, invalid = await schema_builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )

    assert fake.calls == 2
    assert spec.shop_name == "Crust and Crumb"
    assert valid is False
    assert invalid


@pytest.mark.asyncio
async def test_upstream_exception_falls_back(monkeypatch):
    class _Boom(Exception):
        pass

    fake = _FakeClient([_Boom("upstream down"), _Boom("upstream down")])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)

    spec, valid, invalid = await schema_builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )

    assert fake.calls == 1
    assert spec.shop_name == "Crust and Crumb"
    assert valid is False
    assert any(item["field"] == "llm" for item in invalid)


@pytest.mark.asyncio
async def test_correction_retry_recovers_valid_model_output(monkeypatch):
    first = (
        '{"shop_name": "Crust and Crumb", "category": "food", '
        '"products": [{"name": "Imaginary Cake", "price": 350, "currency": "INR"}]}'
    )
    second = (
        '{"shop_name": "Crust and Crumb", "category": "food", '
        '"products": [{"name": "Sourdough", "price": 180, "currency": "INR"}]}'
    )
    fake = _FakeClient([first, second])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)

    spec, valid, invalid = await schema_builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )

    assert fake.calls == 2
    assert spec.source == "groq"
    assert valid is True
    assert invalid == []


@pytest.mark.asyncio
async def test_ungrounded_model_fact_is_flagged_and_retried(monkeypatch):
    bad = (
        '{"shop_name": "Crust and Crumb", "category": "food", '
        '"products": [{"name": "Sourdough", "price": 999, "currency": "INR"}]}'
    )
    fake = _FakeClient([bad, bad])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)

    spec, valid, invalid = await schema_builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )

    assert fake.calls == 2
    assert valid is False
    assert any(item["field"].startswith("products") for item in invalid)


def test_no_marker_shop_names_are_parsed_and_priceless_cases_are_invalid():
    assert schema_builder._shop_name("Rahul Electronics in Pune sells smart watches 2500") == "Rahul Electronics"
    assert schema_builder._shop_name("Sharma Plumbing Services, Nashik. Tap repair 300") == "Sharma Plumbing Services"
    assert schema_builder._shop_name("A shop with no useful detail") is None
    assert schema_builder._shop_name("The best shop in the world, price 100") is not None


@pytest.mark.asyncio
async def test_explicit_timeout_falls_back_with_labelled_reason(monkeypatch):
    class _SlowClient(_FakeClient):
        def _create(self, **kwargs):
            self.calls += 1
            time.sleep(0.05)
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content="{}"))],
                usage=SimpleNamespace(total_tokens=1),
            )

    fake = _SlowClient(["{}"])
    monkeypatch.setattr(schema_builder, "groq_client", lambda *_a, **_k: fake)
    monkeypatch.setattr(schema_builder, "EXTRACTION_TIMEOUT_SECONDS", 0.01)

    spec, valid, invalid = await schema_builder.extract_storefront_spec(
        "Bakery named Crust and Crumb, sourdough 180"
    )

    assert fake.calls == 1
    assert spec.source == "fallback"
    assert valid is False
    assert {"field": "llm", "reason": "live extraction timed out"} in invalid
    assert all(set(item) == {"field", "reason"} for item in invalid)


CAFE = "Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50."
ELECTRONICS = "Rahul Electronics in Pune sells Headphones Rs 3,499 and Laptop Rs 54,990."


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "brief, expected",
    [
        (ELECTRONICS, [("Headphones", 3499, "INR"), ("Laptop", 54990, "INR")]),
        (CAFE, [("Tea", 20, "INR"), ("Coffee", 50, "INR")]),
        ("Sun Cafe sells Tea 20, Green Tea at Rs. 99.50 and Coffee ₹0.",
         [("Tea", 20, "INR"), ("Green Tea", 99.50, "INR"), ("Coffee", 0, "INR")]),
        ("Shop name: Lotus Electronics. Tablet ₹१,२५०, Laptop Rs. 1,25,000.",
         [("Tablet", 1250, "INR"), ("Laptop", 125000, "INR")]),
        ("City Electronics sells Charger 1,299 and Adapter for USD 1,249.50.",
         [("Charger", 1299, "INR"), ("Adapter", 1249.50, "USD")]),
        ("Sun Cafe sells Tea for Rs 20 and Tea for Rs 20.", [("Tea", 20, "INR")]),
        ("Sun Cafe. Tea 20\nCoffee 50\nOpen 10 AM to 6 PM. Phone 9123456789.",
         [("Tea", 20, "INR"), ("Coffee", 50, "INR")]),
        ("City Electronics sells Model 15 for ₹1,250.", [("Model 15", 1250, "INR")]),
    ],
)
async def test_exact_fallback_catalog(monkeypatch, brief, expected):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    spec, valid, issues = await schema_builder.extract_storefront_spec(brief)
    assert spec.source == "fallback"
    assert valid and not issues
    assert [(p.name, p.price, p.currency) for p in spec.products] == expected


@pytest.mark.asyncio
@pytest.mark.parametrize("amount", ["Rs 3,49", "₹54,99,0", "1,2,345", "Rs. 3,499.50.50"])
async def test_partial_price_is_never_taken_from_a_malformed_amount(monkeypatch, amount):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    spec, valid, issues = await schema_builder.extract_storefront_spec(f"Sun Cafe sells Coffee {amount}.")
    assert spec.products == []
    assert not valid
    assert any(issue["field"] == "products" for issue in issues)


def _menu_response(pairs):
    return json.dumps({
        "shop_name": "Sun Cafe",
        "category": "food",
        "products": [{"name": name, "price": price} for name, price in pairs],
    })


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "pairs, retained",
    [
        ([("Tea", 50), ("Coffee", 20)], [("Tea", None), ("Coffee", None)]),
        ([("Tea", 20)], [("Tea", 20)]),
        ([], []),
        ([("Tea", 20), ("Coffee", None)], [("Tea", 20), ("Coffee", None)]),
        ([("Tea", 20), ("Tea", 20), ("Coffee", 50)], [("Tea", 20), ("Coffee", 50)]),
        ([("Cake", 20), ("Tea", 50), ("Coffee", 50)], [("Tea", None), ("Coffee", 50)]),
    ],
)
async def test_model_must_ground_each_price_and_include_each_named_item(monkeypatch, pairs, retained):
    fake = _FakeClient([_menu_response(pairs)])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(CAFE)
    assert fake.calls == 2
    assert spec.source == "groq" and not valid
    assert [(p.name, p.price) for p in spec.products] == retained
    assert issues and all(set(issue) == {"field", "reason"} and issue["reason"] for issue in issues)
    assert all(issue["field"].startswith("products") for issue in issues)
    for index, (_, price) in enumerate(retained):
        if price is None:
            assert any(issue["field"] == f"products.{index}.price" for issue in issues)


@pytest.mark.asyncio
async def test_model_can_correct_swapped_prices_in_a_different_order(monkeypatch):
    fake = _FakeClient([
        _menu_response([("Tea", 50), ("Coffee", 20)]),
        _menu_response([("Coffee", 50), ("Tea", 20)]),
    ])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(CAFE)
    assert fake.calls == 2
    assert spec.source == "groq" and valid and not issues
    assert [(p.name, p.price) for p in spec.products] == [("Coffee", 50), ("Tea", 20)]


@pytest.mark.asyncio
async def test_price_currency_mismatch_is_retried_and_zero_is_preserved(monkeypatch):
    response = json.loads(_menu_response([("Tea", "१,२५०"), ("Coffee", 0)]))
    response["products"][0]["currency"] = "USD"
    bad = json.dumps(response)
    response["products"][0]["currency"] = "₹"
    fake = _FakeClient([bad, json.dumps(response)])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)
    spec, valid, issues = await schema_builder.extract_storefront_spec(
        "Sun Cafe sells Tea ₹1,250 and Coffee for Rs 0."
    )
    assert fake.calls == 2
    assert valid and not issues
    assert [(p.name, p.price, p.currency) for p in spec.products] == [
        ("Tea", 1250, "INR"), ("Coffee", 0, "INR"),
    ]
