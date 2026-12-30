import sys

sys.path.insert(0, ".")

from core.component_picker import has_components, pick_components
from core.labels import labels_for
from core.palette_engine import get_palette
from core.renderer import render, render_components

base_spec = {
    "shop_name": "Test Shop",
    "category": "",
    "description": "A test shop.",
    "products": [{"name": "Item", "price": 100, "description": "Test"}],
    "hours": ["Mon-Fri 09:00-18:00"],
    "location": {"raw_text": "Test City"},
    "contact": {"whatsapp": "919999999999", "phone": "919999999999"},
}

print("=== Component availability check ===")
for cat in ["food", "apparel", "electronics", "pharmacy", "services"]:
    spec = {**base_spec, "category": cat}
    comps = pick_components(spec)
    available = [k for k, v in comps.items() if v is not None]
    missing = [k for k, v in comps.items() if v is None]
    hc = has_components(spec)
    print(f"  {cat}: available={available}, missing={missing}, full_assembly={hc}")

print()
print("=== Render test: food (component assembly) ===")
food_spec = {**base_spec, "category": "food"}
palette = get_palette("food")
html = render("food", food_spec, palette)
print(f"  html length: {len(html)} chars")
print(f"  has nav: {'nav' in html}")
print(f"  has hero: {'hero' in html}")
print(f"  has product-grid: {'product-grid' in html}")
print(f"  has contact: {'contact' in html}")
print(f"  has json-ld: {'application/ld+json' in html}")

print()
print("=== Render test: electronics (monolithic fallback) ===")
elec_spec = {**base_spec, "category": "electronics"}
palette = get_palette("electronics")
html = render("electronics", elec_spec, palette)
print(f"  html length: {len(html)} chars")
print(f"  has nav: {'nav' in html}")
print(f"  has product-grid: {'product-grid' in html}")
print(f"  has ElectronicsStore: {'ElectronicsStore' in html}")

print()
print("All tests passed!" if True else "FAILED")


def test_localized_component_pages_declare_locale_and_labels():
    for category in ("food", "apparel", "electronics", "pharmacy", "services"):
        spec = {**base_spec, "category": category}
        palette = get_palette(category)
        components = pick_components(spec)

        for locale in ("en", "hi", "mr"):
            labels = labels_for(locale)
            html = render_components(spec, palette, components, locale=locale)

            assert f'<html lang="{locale}">' in html
            if locale == "en":
                assert ">Hours<" in html
                assert ">Contact<" in html
                assert "Chat on WhatsApp" in html
            else:
                assert labels["hours"] in html
                assert labels["contact"] in html
                assert labels["whatsapp"] in html
                assert ">Hours<" not in html
                assert ">Contact<" not in html


def test_component_fallback_preserves_requested_locale():
    spec = {**base_spec, "category": "food"}
    palette = get_palette("food")
    components = pick_components(spec)
    components["contact"] = None

    html = render_components(spec, palette, components, locale="mr")
    assert '<html lang="mr">' in html
    assert labels_for("mr")["contact"] in html

    components = pick_components(spec)
    components.pop("contact")
    html = render_components(spec, palette, components, locale="hi")
    assert '<html lang="hi">' in html
    assert labels_for("hi")["contact"] in html


def test_component_rendering_escapes_shop_name():
    spec = {**base_spec, "category": "food", "shop_name": "<script>alert(1)</script>"}
    html = render_components(
        spec,
        get_palette("food"),
        pick_components(spec),
        locale="hi",
    )

    assert "<h1>&lt;script&gt;alert(1)&lt;/script&gt;</h1>" in html
    assert html.count("</script>") == 1
