"""Static storefront labels. Merchant content is supplied separately."""

LABELS = {
    "navigation": ("Main navigation", "मुख्य नेविगेशन", "मुख्य नेव्हिगेशन"),
    "about": ("About", "हमारे बारे में", "आमच्याबद्दल"),
    "food": ("Menu", "मेनू", "मेनू"),
    "apparel": ("Collection", "संग्रह", "संग्रह"),
    "electronics": ("Products", "उत्पाद", "उत्पादने"),
    "pharmacy": ("Medicines", "दवाइयाँ", "औषधे"),
    "services": ("Services", "सेवाएँ", "सेवा"),
    "hours": ("Opening hours", "खुलने का समय", "उघडण्याची वेळ"),
    "contact": ("Contact", "संपर्क", "संपर्क"),
    "whatsapp": ("Contact on WhatsApp", "WhatsApp पर संपर्क करें", "WhatsApp वर संपर्क साधा"),
    "ask_price": ("Ask for price", "कीमत पूछें", "किंमत विचारा"),
    "address": ("Address", "पता", "पत्ता"),
    "phone": ("Phone", "फ़ोन", "फोन"),
    "byline": ("Powered by VoiceFront", "VoiceFront द्वारा निर्मित", "VoiceFront द्वारे तयार"),
}


def labels_for(locale: str) -> dict[str, str]:
    index = {"en": 0, "hi": 1, "mr": 2}.get(locale, 0)
    return {key: translations[index] for key, translations in LABELS.items()}
