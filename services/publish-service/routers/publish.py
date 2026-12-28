"""Publish the exact immutable artifact that clears a fresh server-side audit."""

from __future__ import annotations

import logging
import os
import re

import httpx
from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel

from common_utils.bundles import load_bundle
from common_utils.exceptions import PublishError
from common_utils.security import require_api_key
from core.s3_uploader import publish_storefront

router = APIRouter(prefix="/v1", tags=["publish"], dependencies=[Depends(require_api_key)])
logger = logging.getLogger(__name__)


class PublishRequest(BaseModel):
    version_id: str


class PublishResponse(BaseModel):
    live_url: str
    published_at: str


def _server_side_qa_passed_check(html: str, request_id: str | None = None) -> bool:
    qa_url = os.getenv("QA_URL")
    if not qa_url:
        raise PublishError("PUBLISH_QA_UNAVAILABLE", "QA is not configured.", status_code=503)
    try:
        headers = {"X-Request-ID": request_id} if request_id else None
        result = httpx.post(
            f"{qa_url.rstrip('/')}/v1/qa/run",
            json={"html": html, "auto_repair": False},
            headers=headers,
            timeout=120,
        )
        result.raise_for_status()
        report = result.json()["qa_report"]
        passed = report["passed"]
        critical = report["critical_violations"]
        if type(passed) is not bool or type(critical) is not int or critical < 0:
            raise ValueError("invalid QA report fields")
        if passed != (critical == 0):
            raise ValueError("inconsistent QA report")
        return passed
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
        raise PublishError(
            "PUBLISH_QA_UNAVAILABLE", "A valid QA result could not be obtained.", status_code=502,
        ) from exc


@router.post("/publish", response_model=PublishResponse)
def publish(payload: PublishRequest, request: Request) -> PublishResponse:
    try:
        html = load_bundle(payload.version_id)
    except ValueError as exc:
        raise PublishError("PUBLISH_INVALID_REQUEST", "Invalid storefront version.", status_code=400) from exc
    except FileNotFoundError as exc:
        raise PublishError("PUBLISH_BUNDLE_NOT_FOUND", "Storefront version not found.", status_code=404) from exc

    if not _server_side_qa_passed_check(html, request.headers.get("X-Request-ID")):
        raise PublishError("PUBLISH_QA_NOT_PASSED", "This storefront version did not pass QA.")

    domain = os.getenv("PUBLISH_DOMAIN", "").strip()
    if not re.fullmatch(r"[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+", domain):
        raise PublishError("PUBLISH_NOT_CONFIGURED", "A CloudFront hostname is required.", status_code=503)

    if not os.getenv("PUBLISH_S3_BUCKET", "").strip() or not os.getenv("PUBLISH_CLOUDFRONT_DIST_ID", "").strip():
        raise PublishError("PUBLISH_NOT_CONFIGURED", "S3 and CloudFront configuration is required.", status_code=503)

    region = os.getenv("PUBLISH_AWS_REGION", "").strip()
    if not re.fullmatch(r"[a-z]{2}(?:-[a-z]+)+-[0-9]+", region):
        raise PublishError("PUBLISH_NOT_CONFIGURED", "A valid AWS region is required.", status_code=503)

    result = publish_storefront(html, payload.version_id, payload.version_id, domain)
    logger.info("publish version=%s status=complete", payload.version_id)
    return PublishResponse(live_url=result.live_url, published_at=result.published_at)
