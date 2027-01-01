from __future__ import annotations

import re
import unicodedata

_CURRENCY_PREFIX = re.compile(
    r"(?:₹\s*|(?:रुपये|रुपए|रु\.?)\s*|\b(?:rupees?|inr)\b\s+|\brs(?:\.\s*|\s+))(?=\d)",
    re.IGNORECASE,
)
_CURRENCY_SUFFIX = re.compile(
    r"(?<=\d)\s*(?:रुपये|रुपए|\brupees?\b|\binr\b)(?=\s|$|[.,;!?।])",
    re.IGNORECASE,
)


def normalize_transcript(text: str) -> str:
    """Cleans and standardizes verbatim transcript text."""
    if not text:
        return ""

    cleaned = "".join(
        str(unicodedata.decimal(char)) if char.isdecimal() else char
        for char in text
    )

    # Normalize currency markers only when attached to a numeric amount so
    # ordinary words and product names are never rewritten.
    cleaned = _CURRENCY_PREFIX.sub("Rs ", cleaned)
    cleaned = _CURRENCY_SUFFIX.sub(" Rs", cleaned)

    return re.sub(r"\s+", " ", cleaned).strip()
