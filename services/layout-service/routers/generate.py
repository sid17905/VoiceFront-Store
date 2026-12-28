"""
generate.py — POST /v1/layout/generate

Wires template_classifier → palette_engine → renderer.
"""

from __future__ import annotations

import logging
import os
import re
import unicodedata

from common_utils.bundles import VERSION_HEADER, store_bundle
from core.component_picker import pick_components
from core.palette_engine import get_palette
from core.renderer import render, render_components
from core.template_classifier import select_template
from fastapi import APIRouter, Header, HTTPException, Response
from pydantic import BaseModel
from schemas.entity_types import StorefrontSpec

router = APIRouter()
logger = logging.getLogger(__name__)
StorefrontSpecInput = StorefrontSpec


class StorefrontBundle(BaseModel):
    template_id: str
    html: str


class LayoutErrorResponse(BaseModel):
    error_code: str
    message: str


@router.post(
    "/generate",
    response_model=StorefrontBundle,
    responses={
        422: {"model": LayoutErrorResponse},
        500: {"model": LayoutErrorResponse},
    },
)
def generate_layout(
    spec: StorefrontSpec,
    response: Response,
    accept_language: str = Header(default="en"),
) -> StorefrontBundle:
    spec_dict = spec.model_dump(mode="json", exclude_none=True)
    contact = spec_dict.get("contact", {})
    for field in ("phone", "whatsapp"):
        supplied = contact.get(field, "")
        digits = "".join(str(unicodedata.decimal(char)) for char in supplied if char.isdecimal())
        if not re.fullmatch(r"[\d+\s()-]+", supplied) or not 7 <= len(digits) <= 15:
            contact.pop(field, None)
            continue
        if field == "whatsapp" and len(digits) == 10 and digits[0] in "6789":
            digits = "91" + digits
        contact[field] = ("+" if field == "phone" and supplied.lstrip().startswith("+") else "") + digits
    requested = accept_language.split(",", 1)[0].split(";", 1)[0].strip().lower()
    locale = requested.split("-", 1)[0]
    if locale not in {"en", "hi", "mr"}:
        locale = "en"

    try:
        template_id = select_template(spec_dict)
    except (KeyError, ValueError) as exc:
        raise HTTPException(
            status_code=422,
            detail={
                "error_code": "LAYOUT_NO_TEMPLATE_MATCH",
                "message": str(exc),
            },
        )

    try:
        palette = get_palette(spec.category)
    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail={
                "error_code": "LAYOUT_NO_TEMPLATE_MATCH",
                "message": str(exc),
            },
        )

    try:
        if os.getenv("LAYOUT_APPROVED_COMPONENTS") == "1":
            html = render_components(
                spec_dict,
                palette,
                pick_components(spec_dict),
                locale=locale,
            )
        else:
            html = render(template_id, spec_dict, palette, locale=locale)
        version_id = store_bundle(html)
    except Exception as exc:
        logger.error("layout render/storage failed type=%s", type(exc).__name__)
        raise HTTPException(
            status_code=500,
            detail={
                "error_code": "LAYOUT_RENDER_FAILED",
                "message": "Unable to render and save the storefront.",
            },
        )

    response.headers[VERSION_HEADER] = version_id
    response.headers["Content-Language"] = locale
    response.headers["Vary"] = "Accept-Language"
    logger.info("layout version=%s template=%s locale=%s", version_id, template_id, locale)
    return StorefrontBundle(template_id=template_id, html=html)
