import json
import re
import sys
from pathlib import Path

_LAYOUT_DIR = Path(__file__).resolve().parents[1]
if str(_LAYOUT_DIR) not in sys.path:
    sys.path.insert(0, str(_LAYOUT_DIR))

from core.component_picker import COMPONENT_LIB_DIR, has_components, pick_components
from core.labels import labels_for
from core.palette_engine import get_palette
from core.renderer import render, render_components

CATEGORIES = ("food", "apparel", "electronics", "pharmacy", "services")
LOCALES = ("en", "hi", "mr")
SCHEMA_TYPES = {
    "food": "FoodEstablishment",
    "apparel": "ClothingStore",
    "electronics": "ElectronicsStore",
    "pharmacy": "PharmacyOrDrugstore",
    "services": "LocalBusiness",
}
SECTIONS = ("nav", "hero", "product_grid", "contact")

BASE_SPEC = {
    "shop_name": "Matrix Test Shop",
    "description": "A test shop for the layout matrix.",
    "products": [{"name": "Item", "price": 100, "description": "Test item"}],
    "hours": ["Mon-Fri 09:00-18:00"],
    "location": {"address": "1 Main Road", "city": "Pune", "state": "MH", "pincode": "411001"},
    "contact": {"whatsapp": "919999999999", "phone": "919999999999"},
}


def _json_ld(html: str) -> dict:
    match = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)
    assert match is not None
    return json.loads(match.group(1).replace("<\\/", "</"))


def test_component_inventory_covers_all_categories_and_sections():
    approved = 0
    counts: dict[tuple[str, str], int] = {}
    for section in SECTIONS:
        for entry_file in sorted((COMPONENT_LIB_DIR / section).glob("*.json")):
            entry = json.loads(entry_file.read_text(encoding="utf-8"))
            assert entry["review_status"] == "APPROVED", entry_file
            assert entry["section_type"] == section, entry_file
            key = (section, entry["category"])
            counts[key] = counts.get(key, 0) + 1
            approved += 1

    assert approved == 84
    for section in SECTIONS:
        for category in CATEGORIES:
            assert counts.get((section, category), 0) > 0, (section, category)

    for category in CATEGORIES:
        spec = {**BASE_SPEC, "category": category}
        assert has_components(spec)
        assert all(value is not None for value in pick_components(spec).values())


def test_full_layout_matrix_renders_both_modes_for_all_locales():
    for category in CATEGORIES:
        spec = {**BASE_SPEC, "category": category}
        palette = get_palette(category)
        components = pick_components(spec)

        for locale in LOCALES:
            labels = labels_for(locale)
            monolith = render(category, spec, palette, locale=locale)
            component_page = render_components(spec, palette, components, locale=locale)

            for html in (monolith, component_page):
                assert f'<html lang="{locale}">' in html
                assert labels["contact"] in html
                assert "wa.me/919999999999" in html
                assert "Item" in html
                assert "100" in html
                assert html.count("application/ld+json") == 1
                assert 'name="viewport"' in html

                payload = _json_ld(html)
                assert payload["@type"] == SCHEMA_TYPES[category]
                assert payload["name"] == spec["shop_name"]
                assert payload["url"] == "https://wa.me/919999999999"
                assert payload["openingHours"] == spec["hours"]

            if locale == "en":
                assert ">Hours<" in component_page
            else:
                assert labels["hours"] in component_page
                assert ">Hours<" not in component_page
                assert ">Contact<" not in component_page

            assert component_page != monolith
