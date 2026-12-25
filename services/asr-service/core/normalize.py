from __future__ import annotations

import re
import unicodedata


def normalize_transcript(text: str) -> str:
    """Cleans and standardizes verbatim transcript text."""
    if not text:
        return ""

    cleaned = "".join(
        str(unicodedata.decimal(char)) if char.isdecimal() else char
        for char in text
    )

    # Normalize the currency label without changing the numeric amount.
    cleaned = re.sub(r"₹\s*", "Rs ", cleaned)
    cleaned = re.sub(
        r"\b(?:rupees|inr)\b|\brs\.?",
        "Rs ",
        cleaned,
        flags=re.IGNORECASE,
    )

    return re.sub(r"\s+", " ", cleaned).strip()
