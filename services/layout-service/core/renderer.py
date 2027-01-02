"""
services/layout-service/core/renderer.py

Jinja2 server-side render.

Security notes (audit S1/S2/S5/S6/S7):
- autoescape is ON for every template, including .jinja2.
- JSON-LD is serialised in Python and its `</` sequences are escaped so a
  description cannot terminate the <script> block.
- The fallback page is a real template (_fallback.jinja2), not a str.format
  shell — the old shell contained unescaped JS braces and always raised.
- No invented contact data or dead asset paths are emitted.

All conditional structure is resolved before the template sees the context
(Architect.md L4): templates never call back into Python.
"""

from __future__ import annotations

import json
import logging
import os
import re
from pathlib import Path
from typing import Any

from core.palette_engine import Palette, readable_palette, vary_palette
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup, escape

logger = logging.getLogger(__name__)

_configured_dir = os.environ.get("LAYOUT_TEMPLATE_DIR", "").strip()
_TEMPLATE_DIR = (
    Path(_configured_dir) if _configured_dir
    else Path(__file__).resolve().parents[1] / "templates"
)

_env = Environment(
    loader=FileSystemLoader(str(_TEMPLATE_DIR)),
    autoescape=True,
    trim_blocks=True,
    lstrip_blocks=True,
)


_SUPPORTED_LOCALES = {"en", "hi", "mr"}

# Approved component-library files are read-only at runtime and contain static
# English labels. These translations are applied to the template source before
# rendering, so merchant data supplied through Jinja variables is never
# rewritten and still passes through autoescaping.
_COMPONENT_LOCALE_STRINGS: dict[str, dict[str, str]] = {
    "hi": {
        "Discover top quality items and personalized service.": "बेहतरीन गुणवत्ता वाली वस्तुएँ और व्यक्तिगत सेवा खोजें।",
        "Welcome to {{ shop_name }}": "स्वागत है {{ shop_name }}",
        "Get in Touch": "संपर्क करें",
        "Direct Order": "सीधा ऑर्डर",
        "Instant confirmation on WhatsApp with zero platform commissions.": "WhatsApp पर तुरंत पुष्टि, शून्य प्लेटफ़ॉर्म कमीशन।",
        "Need Price Quote or Bulk Order?": "कीमत का कोटेशन या थोक ऑर्डर चाहिए?",
        "Chat directly with the store owner for live availability and offers.": "लाइव उपलब्धता और ऑफ़र के लिए सीधे स्टोर मालिक से बात करें।",
        "Boutique Inquiries &amp; Custom Fitting": "बुटीक पूछताछ और कस्टम फिटिंग",
        "Message directly for fabric choices, measurements, and wholesale queries.": "कपड़े के विकल्प, माप और थोक पूछताछ के लिए सीधे संदेश भेजें।",
        "Emergency &amp; Home Delivery Support": "आपातकालीन और होम डिलीवरी सहायता",
        "Need urgent medicines delivered to your doorstep? Share your list on WhatsApp.": "क्या आपको दवाइयाँ घर तक तुरंत चाहिए? अपनी सूची WhatsApp पर भेजें।",
        "Send your requirement and preferred time slot directly on WhatsApp.": "अपनी आवश्यकता और पसंदीदा समय WhatsApp पर सीधे भेजें।",
        "WhatsApp Tech Support": "WhatsApp तकनीकी सहायता",
        "Call Direct": "सीधे कॉल करें",
        "Call Store": "स्टोर पर कॉल करें",
        "Starting from": "शुरुआती कीमत",
        "IN STOCK": "स्टॉक में",
        "Your trusted pharmacy": "आपकी भरोसेमंद फार्मेसी",
        "Curated Indian Boutique": "चयनित भारतीय बुटीक",
        "Fast home delivery in 2 hours": "2 घंटे में तेज़ होम डिलीवरी",
        "In-store Pickup & Delivery": "स्टोर से पिकअप और डिलीवरी",
        "Fresh Daily &bull; Authentic Taste": "हर दिन ताज़ा • असली स्वाद",
        "VERIFIED DEALER": "सत्यापित डीलर",
        "Verified Local Service Professional": "सत्यापित स्थानीय सेवा पेशेवर",
        "⚡ Genuine Products &bull; Instant Warranty": "⚡ असली उत्पाद • तुरंत वारंटी",
        "⚡ Same-Day Service": "⚡ उसी दिन सेवा",
        "⭐ 4.9 Rated": "⭐ 4.9 रेटिंग",
        "🏥 LICENSED CHEMIST &bull; GENUINE MEDICINES": "🏥 लाइसेंस प्राप्त केमिस्ट • असली दवाइयाँ",
        "📄 Send Prescription on WhatsApp": "📄 WhatsApp पर पर्चा भेजें",
        "📍 Location": "📍 स्थान",
        "🛡️ Transparent Rates": "🛡️ पारदर्शी दरें",
        "Order Now": "अभी ऑर्डर करें",
        "Daily Specials": "विशेष मेन्यू",
        "Book an Appointment with {{ shop_name }}": "अपॉइंटमेंट बुक करें: {{ shop_name }}",
        "Order Direct From {{ shop_name }}": "सीधे ऑर्डर करें: {{ shop_name }}",
        "Book service": "सेवा बुक करें",
        "Boutique contact": "बुटीक संपर्क",
        "Brand intro": "ब्रांड परिचय",
        "Contact and Hours": "संपर्क और समय",
        "Contact information": "संपर्क जानकारी",
        "Customer support": "ग्राहक सहायता",
        "Pharmacy delivery": "फार्मेसी डिलीवरी",
        "Pharmacy service": "फार्मेसी सेवा",
        "Service banner": "सेवा बैनर",
        "Tech banner": "टेक बैनर",
        "Welcome section": "स्वागत अनुभाग",
        "Store contact": "स्टोर संपर्क",
    },
    "mr": {
        "Discover top quality items and personalized service.": "उत्तम दर्जाच्या वस्तू आणि वैयक्तिक सेवा शोधा.",
        "Welcome to {{ shop_name }}": "स्वागत आहे {{ shop_name }}",
        "Get in Touch": "संपर्क साधा",
        "Direct Order": "थेट ऑर्डर",
        "Instant confirmation on WhatsApp with zero platform commissions.": "WhatsApp वर तात्काळ पुष्टी, शून्य प्लॅटफॉर्म कमिशन.",
        "Need Price Quote or Bulk Order?": "किंमत कोटेशन किंवा घाऊक ऑर्डर हवी आहे?",
        "Chat directly with the store owner for live availability and offers.": "थेट उपलब्धता आणि ऑफरसाठी स्टोअर मालकाशी थेट बोला.",
        "Boutique Inquiries &amp; Custom Fitting": "बुटीक चौकशी आणि कस्टम फिटिंग",
        "Message directly for fabric choices, measurements, and wholesale queries.": "कापडाचे पर्याय, माप आणि घाऊक चौकशीसाठी थेट संदेश पाठवा.",
        "Emergency &amp; Home Delivery Support": "आपत्कालीन आणि होम डिलिव्हरी सहाय्य",
        "Need urgent medicines delivered to your doorstep? Share your list on WhatsApp.": "तुम्हाला औषधे तातडीने घरपोच हवी आहेत? तुमची यादी WhatsApp वर पाठवा.",
        "Send your requirement and preferred time slot directly on WhatsApp.": "तुमची आवश्यकता आणि पसंतीची वेळ थेट WhatsApp वर पाठवा.",
        "WhatsApp Tech Support": "WhatsApp तांत्रिक सहाय्य",
        "Call Direct": "थेट कॉल करा",
        "Call Store": "स्टोअरला कॉल करा",
        "Starting from": "सुरुवातीची किंमत",
        "IN STOCK": "स्टॉकमध्ये",
        "Your trusted pharmacy": "तुमची विश्वासू फार्मसी",
        "Curated Indian Boutique": "निवडक भारतीय बुटीक",
        "Fast home delivery in 2 hours": "2 तासांत जलद होम डिलिव्हरी",
        "In-store Pickup & Delivery": "स्टोअरमधून पिकअप आणि डिलिव्हरी",
        "Fresh Daily &bull; Authentic Taste": "दररोज ताजे • खरे चव",
        "VERIFIED DEALER": "प्रमाणित डीलर",
        "Verified Local Service Professional": "प्रमाणित स्थानिक सेवा व्यावसायिक",
        "⚡ Genuine Products &bull; Instant Warranty": "⚡ खरे उत्पादन • तात्काळ वॉरंटी",
        "⚡ Same-Day Service": "⚡ त्याच दिवशी सेवा",
        "⭐ 4.9 Rated": "⭐ 4.9 रेटिंग",
        "🏥 LICENSED CHEMIST &bull; GENUINE MEDICINES": "🏥 परवानाधारक केमिस्ट • खरी औषधे",
        "📄 Send Prescription on WhatsApp": "📄 WhatsApp वर प्रिस्क्रिप्शन पाठवा",
        "📍 Location": "📍 स्थान",
        "🛡️ Transparent Rates": "🛡️ पारदर्शक दर",
        "Order Now": "आता ऑर्डर करा",
        "Daily Specials": "विशेष मेनू",
        "Book an Appointment with {{ shop_name }}": "अपॉइंटमेंट बुक करा: {{ shop_name }}",
        "Order Direct From {{ shop_name }}": "थेट ऑर्डर करा: {{ shop_name }}",
        "Book service": "सेवा बुक करा",
        "Boutique contact": "बुटीक संपर्क",
        "Brand intro": "ब्रँड परिचय",
        "Contact and Hours": "संपर्क आणि वेळ",
        "Contact information": "संपर्क माहिती",
        "Customer support": "ग्राहक सहाय्य",
        "Pharmacy delivery": "फार्मसी डिलिव्हरी",
        "Pharmacy service": "फार्मसी सेवा",
        "Service banner": "सेवा बॅनर",
        "Tech banner": "टेक बॅनर",
        "Welcome section": "स्वागत विभाग",
        "Store contact": "स्टोअर संपर्क",
    },
}


def _normalize_locale(locale: str) -> str:
    return locale if locale in _SUPPORTED_LOCALES else "en"


def _localize_component_template(
    source: str,
    labels: dict[str, str],
    category: str,
    locale: str,
) -> str:
    """Localize known static labels in an approved component template."""
    if locale == "en":
        return source

    category_label = labels.get(category, labels["services"])
    replacements = dict(_COMPONENT_LOCALE_STRINGS[locale])
    common = {
        "Main navigation": labels["navigation"],
        "Main Navigation": labels["navigation"],
        "Hours": labels["hours"],
        "Timings": labels["hours"],
        "Opening Hours": labels["hours"],
        "Contact": labels["contact"],
        "Phone:": f"{labels['phone']}:",
        "Products": category_label,
        "Collection": category_label,
        "Menu": category_label,
        "Medicines": category_label,
        "Services": category_label,
        "Our Offerings": category_label,
        "Our Products": category_label,
        "Our Collection": category_label,
        "Our Menu": category_label,
        "Specialty Menu": category_label,
        "Available OTC Medicines &amp; Essentials": category_label,
        "Services &amp; Standard Pricing": category_label,
        "Product Catalog": category_label,
        "Menu items": category_label,
        "Service list": category_label,
        "Order via WhatsApp": labels["whatsapp"],
        "Chat on WhatsApp": labels["whatsapp"],
        "WhatsApp Us": labels["whatsapp"],
        "WhatsApp Order": labels["whatsapp"],
        "WhatsApp Booking": labels["whatsapp"],
        "About us": labels["about"],
    }
    for english, translated in common.items():
        replacements.setdefault(english, translated)

    ordered = sorted(replacements, key=len, reverse=True)

    def localize_text(value: str) -> str:
        for english in ordered:
            if english in value:
                value = value.replace(english, replacements[english])
        return value

    source = re.sub(
        r'aria-label="([^"]*)"',
        lambda match: f'aria-label="{localize_text(match.group(1))}"',
        source,
    )
    return re.sub(
        r">([^<>]+)<",
        lambda match: f">{localize_text(match.group(1))}<",
        source,
    )


def _resolve_image_url(product_name: str, category: str) -> str:
    """Return a local asset path for the product image.

    All assets live under ``/assets/<category>/`` and are chosen by the
    most specific keyword match.  If nothing is found a generic
    branded‑gradient placeholder is returned.
    """
    name_lower = product_name.lower()

    # Category‑specific keyword → asset
    assets: dict[str, dict[str, str]] = {
        "services": {
            "gym": "assets/services/dumbbell.svg",
            "fitness": "assets/services/dumbbell.svg",
            "workout": "assets/services/dumbbell.svg",
            "training": "assets/services/dumbbell.svg",
            "iron": "assets/services/dumbbell.svg",
        },
        "food": {
            "coffee": "assets/food/coffee.svg",
            "cafe": "assets/food/coffee.svg",
            "espresso": "assets/food/coffee.svg",
            "tea": "assets/food/tea.svg",
        },
        "electronics": {
            "phone": "assets/electronics/phone.svg",
            "laptop": "assets/electronics/laptop.svg",
            "gadget": "assets/electronics/gadget.svg",
        },
        "apparel": {
            "shirt": "assets/apparel/shirt.svg",
            "dress": "assets/apparel/dress.svg",
            "saree": "assets/apparel/saree.svg",
        },
        "pharmacy": {
            "medicine": "assets/pharmacy/medicine.svg",
            "drug": "assets/pharmacy/drug.svg",
            "healthcare": "assets/pharmacy/healthcare.svg",
        },
    }

    # Find a keyword that belongs to the current category.
    chosen = None
    if category in assets:
        for kw, path in assets[category].items():
            if kw in name_lower:
                chosen = path
                break

    if chosen:
        return chosen

    # No keyword matched – return a branded gradient placeholder.
    return f"assets/{category}/placeholder.svg"



def _price_display(value: Any, currency: str = "INR", ask_price: str = "Ask for price") -> str:
    """Format a price without ever raising.

    `ProductItem.price` is `float | str | None`; the templates previously did
    `"%.0f" | format(product.price)`, which raises on None and on string prices.
    """
    if value is None or value == "":
        return ask_price
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, (int, float)):
        symbol = {"INR": "₹", "USD": "$", "EUR": "€", "GBP": "£"}.get(currency, f"{currency} ")
        precision = 0 if value % 1 == 0 else 2
        return f"{symbol}{value:,.{precision}f}"
    return str(value)


def _location_display(location: dict[str, Any] | None) -> str:
    """Join the address fields that actually exist on LocationInfo.

    The templates used to read `location.raw_text`, a field removed from the
    schema, so address output was always blank.
    """
    if not isinstance(location, dict):
        return ""
    parts = [
        location.get("address"),
        location.get("city"),
        location.get("state"),
        location.get("pincode"),
    ]
    return ", ".join(str(p).strip() for p in parts if p and str(p).strip())


def _placeholder_svg(label: str, color: str = "#64748b") -> str:
    """Deterministic inline placeholder — no missing asset paths, no network."""
    from html import escape as _escape
    from urllib.parse import quote

    text = _escape((label or "Item")[:14])
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="144" height="144">'
        f'<rect width="100%" height="100%" fill="{color}"/>'
        f'<text x="50%" y="52%" text-anchor="middle" fill="#ffffff" '
        f'font-family="sans-serif" font-size="14">{text}</text></svg>'
    )
    return "data:image/svg+xml;charset=utf-8," + quote(svg)


def _build_context(spec: dict[str, Any], palette: Palette, locale: str = "en") -> dict[str, Any]:
    from core.labels import labels_for

    locale = _normalize_locale(locale)
    labels = labels_for(locale)
    category = spec.get("category", "services")

    # Local, self-contained hero image. No third-party request from a
    # customer-facing page, and nothing to 404.
    hero_image = _placeholder_svg(spec.get("shop_name", "Store"), palette.primary)

    products = []
    for p in (spec.get("products") or []):
        p_copy = dict(p)
        p_copy["price_display"] = _price_display(
            p.get("price"), p.get("currency", "INR"), labels["ask_price"],
        )
        p_copy["thumbnail"] = (
            p.get("image_url")
            or _icon_svg(p.get("name", "Item"), palette.secondary, category)
        )
        products.append(p_copy)

    contact = spec.get("contact") or {}
    whatsapp = str(contact.get("whatsapp") or "").strip()

    return {
        "shop_name": spec["shop_name"],
        "locale": locale,
        "labels": labels,
        "has_contact": bool(whatsapp or contact.get("phone") or _location_display(spec.get("location"))),
        "category": category,
        "description": spec.get("description", ""),
        "products": products,
        "hours": spec.get("hours", []),
        "location": spec.get("location"),
        "location_display": _location_display(spec.get("location")),
        "contact": contact,
        "whatsapp_number": whatsapp,
        "hero_image": hero_image,
        "json_ld": _render_json_ld(spec),
        "primary": palette.primary,
        "secondary": palette.secondary,
        "accent": palette.accent,
        "text": palette.text,
        "background": palette.background,
    }


def _render_json_ld(spec: dict[str, Any]) -> Markup:
    """Serialise JSON-LD safely for inline use in a <script> block."""
    schema_type = {
        "food": "FoodEstablishment",
        "apparel": "ClothingStore",
        "electronics": "ElectronicsStore",
        "pharmacy": "PharmacyOrDrugstore",
        "services": "LocalBusiness",
    }.get(spec.get("category", "services"), "LocalBusiness")

    data: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": schema_type,
        "name": spec.get("shop_name", ""),
    }
    if spec.get("description"):
        data["description"] = spec["description"]
    if spec.get("products"):
        data["hasOfferCatalog"] = {
            "@type": "OfferCatalog",
            "name": "Products",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {"@type": "Product", "name": p.get("name", "")},
                    "price": p.get("price"),
                    "priceCurrency": p.get("currency", "INR"),
                }
                for p in spec["products"]
                if isinstance(p, dict)
            ],
        }
    if spec.get("hours"):
        data["openingHours"] = list(spec["hours"])
    address = _location_display(spec.get("location"))
    if address:
        data["address"] = {"@type": "PostalAddress", "streetAddress": address}
    contact = spec.get("contact") or {}
    if contact.get("whatsapp"):
        data["url"] = f"https://wa.me/{contact['whatsapp']}"
    if contact.get("phone"):
        data["telephone"] = str(contact["phone"])

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return Markup(f'<script type="application/ld+json">{payload}</script>')


def render(
    template_id: str,
    spec: dict[str, Any],
    palette: Palette,
    *,
    locale: str = "en",
) -> str:
    """Render a category template, falling back to the generic shell.

    Only template-level failures trigger the fallback. Data errors are allowed
    to raise so callers see a real 500 instead of a silently degraded page.
    """
    from jinja2 import TemplateError

    palette = readable_palette(vary_palette(palette, str(spec.get('shop_name', ''))))
    ctx = _build_context(spec, palette, locale)
    template_ctx = {
        "shop_name": ctx["shop_name"],
        "category": ctx["category"],
        "locale": ctx["locale"],
        "labels": ctx["labels"],
        "has_contact": ctx["has_contact"],
        "description": ctx["description"],
        "products": ctx["products"],
        "hours": ctx["hours"],
        "location": ctx["location"],
        "location_display": ctx["location_display"],
        "contact": ctx["contact"],
        "whatsapp_number": ctx["whatsapp_number"],
        "hero_image": ctx["hero_image"],
        "json_ld": ctx["json_ld"],
        "colors": {
            "primary": palette.primary,
            "secondary": palette.secondary,
            "accent": palette.accent,
            "text": palette.text,
            "background": palette.background,
        },
    }

    try:
        template = _env.get_template(f"{template_id}.jinja2")
        return template.render(**template_ctx)
    except TemplateError as exc:
        logger.warning(
            "template %r unavailable (%s); using fallback",
            template_id, type(exc).__name__,
            extra={"template_id": template_id},
        )
        fallback = _env.get_template("_fallback.jinja2")
        return fallback.render(**template_ctx)


def _component_fields(section: str, source: str, ctx: dict[str, Any]) -> str:
    """Adapt the read-only library's markup before binding merchant values."""
    catalog = "services" if ctx["category"] == "services" else "products"
    if section == "nav":
        source = source.replace('href="#products"', f'href="#{catalog}"')
        for target, field in ((catalog, "products"), ("hours", "hours"), ("contact", "has_contact")):
            if not ctx[field]:
                source = re.sub(rf'<a href="#{target}">[^<]*</a>', "", source)
    elif section == "product_grid":
        # Both legacy grid formats hard-code rupees. One rounds to integers,
        # the other hides zero prices. Use the same formatter as the templates.
        source = source.replace('id="products"', f'id="{catalog}"')
        source = source.replace('{% if product.price %}', '{% if product.price_display %}')
        source = source.replace('₹{{ "%.0f" | format(product.price) }}', '{{ product.price_display }}')
        source = source.replace('₹{{ product.price }}', '{{ product.price_display }}')
        # Only the primary color is adjusted for legibility on light cards.
        source = source.replace("color:{{ colors.accent }};", "color:{{ colors.primary }};")
    elif section == "contact":
        # Match the dark green behind white WhatsApp text in the templates.
        source = source.replace("background:#25D366;", "background:#145637;")
        source = source.replace("{{ location.raw_text }}", "{{ location_display }}")
        # Some contact variants have a heading but no address slot. Bind the
        # same address as JSON-LD through Jinja so merchant text stays escaped.
        if ctx["location_display"] and "location_display" not in source:
            source = source.replace(
                "</h2>", "</h2><p>{{ labels.address }}: {{ location_display }}</p>", 1,
            )
        if '<div class="hours">' in source:
            source = source.replace('<div class="hours">', '<div class="hours" id="hours">', 1)
        elif ctx["hours"] and 'id="hours"' not in source:
            source += (
                '<section id="hours"><h2>{{ labels.hours }}</h2><ul>'
                '{% for line in hours %}<li>{{ line }}</li>{% endfor %}</ul></section>'
            )
    return source


def render_components(
    spec: dict[str, Any],
    palette: Palette,
    components: dict[str, dict[str, Any] | None],
    *,
    locale: str = "en",
) -> str:
    """Assemble an approved component variant per section type.

    Falls back to the monolithic category template when any section is
    missing. Invariant: passing `components` must change the output.
    """
    locale = _normalize_locale(locale)
    section_order = ("nav", "hero", "product_grid", "contact")
    if not components or any(components.get(section) is None for section in section_order):
        return render(spec.get("category", "services"), spec, palette, locale=locale)

    palette = readable_palette(vary_palette(palette, str(spec.get('shop_name', ''))))
    ctx = _build_context(spec, palette, locale)
    ctx["colors"] = {
        "primary": palette.primary,
        "secondary": palette.secondary,
        "accent": palette.accent,
        "text": palette.text,
        "background": palette.background,
    }

    from jinja2 import BaseLoader
    from jinja2.sandbox import SandboxedEnvironment

    sandbox = SandboxedEnvironment(loader=BaseLoader(), autoescape=True)
    sections: list[str] = []
    for section in section_order:
        variant = components[section]
        html_source = _localize_component_template(
            _component_fields(section, variant.get("html", ""), ctx),
            ctx["labels"],
            ctx["category"],
            locale,
        )
        body = sandbox.from_string(html_source).render(**ctx)
        css = sandbox.from_string(variant.get("css", "")).render(**ctx)
        sections.append(f"<style>{css}</style>{body}" if css else body)

    description_meta = (
        f'<meta name="description" content="{escape(ctx["description"])}">'
        if ctx["description"] else ""
    )
    page = (
        f"<!DOCTYPE html><html lang=\"{ctx['locale']}\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
        f"{description_meta}<title>{escape(ctx['shop_name'])}</title>{ctx['json_ld']}"
        "<style>"
        ".nav-links { display: flex; flex-wrap: wrap; gap: 4px 16px; }"
        "a { display: inline-flex; align-items: center; min-width: 24px; min-height: 24px; }"
        "</style></head><body><main>"
        + "".join(sections)
        + "</main></body></html>"
    )
    return page


def _icon_svg(label: str, color: str, category: str) -> str:
    """Deterministic inline illustration: gradient tile plus a keyword-matched emoji."""
    from urllib.parse import quote
    n = (label or "").lower()
    icons = [
        ("cake", "\U0001F370"), ("cookie", "\U0001F36A"), ("bread", "\U0001F35E"), ("pizza", "\U0001F355"),
        ("burger", "\U0001F354"), ("biryani", "\U0001F35B"), ("rice", "\U0001F35B"), ("coffee", "\u2615"),
        ("tea", "\U0001F375"), ("sweet", "\U0001F36C"), ("ice", "\U0001F366"), ("juice", "\U0001F9C3"),
        ("shirt", "\U0001F455"), ("jean", "\U0001F456"), ("dress", "\U0001F457"), ("saree", "\U0001F97B"),
        ("shoe", "\U0001F45F"), ("jacket", "\U0001F9E5"), ("phone", "\U0001F4F1"), ("screen", "\U0001F4F1"),
        ("laptop", "\U0001F4BB"), ("battery", "\U0001F50B"), ("charger", "\U0001F50C"), ("tv", "\U0001F4FA"),
        ("headphone", "\U0001F3A7"), ("repair", "\U0001F527"), ("syrup", "\U0001F9F4"), ("tablet", "\U0001F48A"),
        ("paracetamol", "\U0001F48A"), ("medicine", "\U0001F48A"), ("gym", "\U0001F3CB"), ("haircut", "\u2702"),
    ]
    defaults = {"food": "\U0001F37D", "apparel": "\U0001F455", "electronics": "\U0001F50C",
                "pharmacy": "\U0001F48A", "services": "\U0001F6E0"}
    emoji = next((e for k, e in icons if k in n), defaults.get(category, "\U0001F6CD"))
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="160">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0.55"/>'
        '</linearGradient></defs><rect width="100%" height="100%" fill="url(#g)"/>'
        f'<text x="50%" y="62%" text-anchor="middle" font-size="72">{emoji}</text></svg>'
    )
    return "data:image/svg+xml;charset=utf-8," + quote(svg)


def _suggested_products(category: str) -> list:
    """Generic, price-less sample items so an empty product list never renders an empty page."""
    names = {
        "food": ["Cake", "Cookies", "Bread", "Coffee"],
        "apparel": ["Shirt", "Jeans", "Dress", "Jacket"],
        "electronics": ["Phone", "Laptop", "Charger", "Headphones"],
        "pharmacy": ["Medicine", "Syrup", "Vitamins", "First Aid Kit"],
        "services": ["Consultation", "Repair Service", "Installation", "Maintenance"],
    }.get(category, ["Item 1", "Item 2", "Item 3"])
    return [{"name": n, "price": None, "description": "Sample item - replace with your own",
             "is_suggested": True} for n in names]
