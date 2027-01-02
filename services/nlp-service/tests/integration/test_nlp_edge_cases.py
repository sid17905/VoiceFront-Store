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


CAFE_BRIEF = "Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50."


def _catalog(items, shop="Sun Cafe", currency="INR"):
    return json.dumps({
        "shop_name": shop,
        "category": "food",
        "products": [
            {"name": name, "price": price, "currency": currency}
            for name, price in items
        ],
    })


@pytest.mark.asyncio
@pytest.mark.parametrize("items,kept,fields", [
    ([("Tea", 50), ("Coffee", 20)], [("Tea", None), ("Coffee", None)],
     {"products.0.price", "products.1.price"}),
    ([("Tea", 20)], [("Tea", 20)], {"products"}),
    ([], [], {"products"}),
    ([("Tea", None), ("Coffee", 50)], [("Tea", None), ("Coffee", 50)], {"products.0.price"}),
])
async def test_model_retries_and_flags_unresolved_catalog(monkeypatch, items, kept, fields):
    """BUG-003: a number elsewhere in the prompt cannot support this price."""
    fake = _FakeClient([_catalog(items)] * 2)
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(CAFE_BRIEF)

    assert fake.calls == 2
    assert valid is False
    assert [(p.name, p.price) for p in spec.products] == kept
    assert {issue["field"] for issue in issues} == fields
    assert all(set(issue) == {"field", "reason"} and issue["reason"] for issue in issues)


@pytest.mark.asyncio
async def test_model_correction_may_reorder_but_must_preserve_pairs(monkeypatch):
    corrected = [("Coffee", 50), ("Tea", 20)]
    fake = _FakeClient([_catalog([("Tea", 50), ("Coffee", 20)]), _catalog(corrected)])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(CAFE_BRIEF)

    assert fake.calls == 2
    assert spec.source == "groq"
    assert valid is True
    assert issues == []
    assert [(p.name, p.price, p.currency) for p in spec.products] == [
        ("Coffee", 50, "INR"), ("Tea", 20, "INR"),
    ]


@pytest.mark.asyncio
@pytest.mark.parametrize("locale,brief,shop,expected", [
    ("en", "Sun Cafe sells Tea ₹20 and Ginger Tea ₹50.", "Sun Cafe",
     [("Tea", 20), ("Ginger Tea", 50)]),
    ("hi", "सूरज कैफे। चाय ₹२० और कॉफी ₹५०।", "सूरज कैफे",
     [("चाय", 20), ("कॉफी", 50)]),
    ("mr", "सूर्य कॅफे। चहा ₹२० आणि कॉफी ₹५०।", "सूर्य कॅफे",
     [("चहा", 20), ("कॉफी", 50)]),
])
async def test_model_corrects_swapped_prices_across_locales(monkeypatch, locale, brief, shop, expected):
    (first, a), (second, b) = expected
    fake = _FakeClient([
        _catalog([(first, b), (second, a)], shop),
        _catalog(expected, shop),
    ])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(brief, language=locale)

    assert fake.calls == 2
    assert valid and not issues
    assert [(p.name, p.price, p.currency) for p in spec.products] == [
        (first, a, "INR"), (second, b, "INR"),
    ]


@pytest.mark.asyncio
@pytest.mark.parametrize("extra", [("Cake", 20), ("Tea", 20)])
async def test_model_cannot_add_or_repeat_products(monkeypatch, extra):
    fake = _FakeClient([_catalog([extra, ("Tea", 20), ("Coffee", 50)])])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(CAFE_BRIEF)

    assert fake.calls == 2
    assert not valid
    assert [issue["field"] for issue in issues] == ["products"]
    assert [(p.name, p.price) for p in spec.products] == [("Tea", 20), ("Coffee", 50)]


@pytest.mark.asyncio
async def test_model_cannot_change_currency_or_leave_a_partial_correction(monkeypatch):
    fake = _FakeClient([
        _catalog([("Tea", 20), ("Coffee", 50)], currency="USD"),
        _catalog([("Tea", 20), ("Coffee", 20)]),
    ])
    monkeypatch.setattr(schema_builder, "groq_client", lambda: fake)

    spec, valid, issues = await schema_builder.extract_storefront_spec(CAFE_BRIEF)

    assert fake.calls == 2
    assert not valid
    assert [issue["field"] for issue in issues] == ["products.1.price"]
    assert [(p.name, p.price, p.currency) for p in spec.products] == [
        ("Tea", 20, "INR"), ("Coffee", None, "INR"),
    ]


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
