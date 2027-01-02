"""S2 — JSON-LD must be valid JSON and must not terminate its script block."""
from __future__ import annotations

import json
import re

import pytest
from bs4 import BeautifulSoup

from core.component_picker import pick_components
from core.palette_engine import get_palette
from core.renderer import render, render_components

CATEGORIES = ["food", "apparel", "electronics", "pharmacy", "services"]
LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def spec(category="food", **overrides):
    base = {
        "shop_name": "Daily Bakery",
        "category": category,
        "description": "Sourdough and coffee",
        "products": [{"name": "Sourdough", "price": 180, "currency": "INR"}],
        "hours": ["Mon-Sat 8-8"],
        "contact": {"whatsapp": "9876543210", "phone": "9876543210"},
        "location": {"address": "12 Hill Rd", "city": "Mumbai", "state": "MH", "pincode": "400050"},
    }
    base.update(overrides)
    return base


@pytest.mark.parametrize("category", CATEGORIES)
def test_jsonld_parses(category):
    html = render(category, spec(category), get_palette(category))
    blocks = LD_RE.findall(html)
    assert blocks, f"no JSON-LD block in {category}"
    data = json.loads(blocks[0])
    assert data["@context"] == "https://schema.org"
    assert data["name"] == "Daily Bakery"


@pytest.mark.parametrize("category", CATEGORIES)
def test_jsonld_type_is_category_specific(category):
    expected = {
        "food": "FoodEstablishment",
        "apparel": "ClothingStore",
        "electronics": "ElectronicsStore",
        "pharmacy": "PharmacyOrDrugstore",
        "services": "LocalBusiness",
    }[category]
    html = render(category, spec(category), get_palette(category))
    assert f'"@type": "{expected}"' in LD_RE.findall(html)[0]


@pytest.mark.parametrize("count", [50, 51, 60])
def test_jsonld_preserves_the_complete_catalog(count):
    products = [
        {"name": f"Tea {i}", "price": i + 0.5, "currency": "INR" if i % 2 else "USD"}
        for i in range(count)
    ]
    html = render("food", spec(products=products), get_palette("food"))
    offers = json.loads(LD_RE.findall(html)[0])["hasOfferCatalog"]["itemListElement"]
    assert [
        (offer["itemOffered"]["name"], offer["price"], offer["priceCurrency"])
        for offer in offers
    ] == [(p["name"], p["price"], p["currency"]) for p in products]


@pytest.mark.parametrize("category", CATEGORIES)
def test_component_contact_matches_jsonld_address(category):
    location = {"address": "12 A & B <Market>", "city": "Pune"}
    store = spec(category, location=location, contact={})
    sections = pick_components(store)
    assert all(sections.values()), "a fallback would bypass the component renderer"
    html = render_components(store, get_palette(category), sections, locale="mr")
    address = json.loads(LD_RE.findall(html)[0])["address"]["streetAddress"]
    assert address == "12 A & B <Market>, Pune"
    contact = BeautifulSoup(html, "html.parser").find(id="contact")
    assert contact is not None
    assert contact.get_text().count(address) == 1


def test_script_terminator_is_neutralised():
    html = render(
        "food",
        spec(description='</script><script>alert(1)</script>'),
        get_palette("food"),
    )
    blocks = LD_RE.findall(html)
    assert len(blocks) == 1, "payload terminated the JSON-LD block"
    data = json.loads(blocks[0])
    assert "</script>" in data["description"]


def test_jsonld_without_optional_fields():
    minimal = {"shop_name": "Bare", "category": "services", "products": []}
    html = render("services", minimal, get_palette("services"))
    data = json.loads(LD_RE.findall(html)[0])
    assert data["name"] == "Bare"
    assert "address" not in data
    assert "url" not in data
