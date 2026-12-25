"""Audit stored storefront versions and retain repairs confirmed by a fresh audit."""

from __future__ import annotations

import logging
import time
from collections import Counter

from bs4 import BeautifulSoup
from fastapi import APIRouter, Response
from pydantic import BaseModel, Field

from common_utils.bundles import VERSION_HEADER, load_bundle, store_bundle
from common_utils.exceptions import QaViolationError
from core.detect_engine import detect_violations, load_rules
from core.history import load_history, record_violations
from core.learn_engine import learn_patch, recalled_patches
from core.repair_engine import repair_document
from core.sort_engine import rank_failure_risk

router = APIRouter(prefix="/v1/qa", tags=["qa"])
logger = logging.getLogger(__name__)


class QaRunRequest(BaseModel):
    version_id: str | None = None
    html: str | None = None
    auto_repair: bool = False


class QaViolationOut(BaseModel):
    rule_id: str
    severity: str
    viewport_width: int
    was_repaired: bool
    repair_source: str | None = None


class QaReportOut(BaseModel):
    passed: bool
    pass_rule: str
    total_violations: int
    critical_violations: int
    repaired_count: int
    avg_repair_latency_ms: float | None
    violations: list[QaViolationOut]
    repair_notes: list[dict[str, str]] = Field(default_factory=list)
    elapsed_ms: float | None = None


class QaRunResponse(BaseModel):
    qa_report: QaReportOut
    status: str
    repaired_html: str | None = None


def _load_bundle_html(version_id: str) -> str:
    try:
        return load_bundle(version_id)
    except ValueError as exc:
        raise QaViolationError("QA_INVALID_REQUEST", "Invalid storefront version.", status_code=400) from exc
    except FileNotFoundError as exc:
        raise QaViolationError("QA_VERSION_NOT_FOUND", "Storefront version not found.", status_code=404) from exc


def _storefront_facts(html: str) -> tuple:
    document = BeautifulSoup(html, "html.parser")
    content = document.body or document
    links = tuple(
        link["href"] for link in content.select("a[href]")
        if link["href"].strip() and link["href"] != "#"
    )
    metadata = tuple(script.get_text() for script in document.select('script[type="application/ld+json"]'))
    return tuple(content.stripped_strings), links, metadata


@router.post("/run", response_model=QaRunResponse)
def run_qa(request: QaRunRequest, response: Response) -> QaRunResponse:
    stored_version = request.version_id if not request.html else None
    if request.html:
        html = request.html
    elif stored_version:
        html = _load_bundle_html(stored_version)
    else:
        raise QaViolationError(
            "QA_INVALID_REQUEST", "Either version_id or html must be provided", status_code=400,
        )

    start = time.monotonic()
    rules = rank_failure_risk(load_rules(), history=load_history())
    violations = detect_violations(html, rules=rules)
    initial_rules = {violation.rule_id for violation in violations}
    record_violations(sorted(initial_rules))

    repaired_count = 0
    avg_repair_latency_ms = None
    repair_notes = []
    repaired_html = None
    if request.auto_repair and violations:
        started_repair = time.monotonic()
        remembered = recalled_patches(html, initial_rules)
        candidate, outcomes = repair_document(html, initial_rules, preferred=remembered)
        repair_ms = (time.monotonic() - started_repair) * 1000
        repair_notes = [
            {"rule_id": outcome.rule_id, "source": outcome.repair_source, "note": outcome.note}
            for outcome in outcomes if not outcome.repaired
        ]
        if any(outcome.repaired for outcome in outcomes):
            rechecked = detect_violations(candidate, rules=rules)
            previous = Counter((v.rule_id, v.viewport_width) for v in violations)
            after = Counter((v.rule_id, v.viewport_width) for v in rechecked)
            remaining = {v.rule_id for v in rechecked}
            confirmed = [
                outcome for outcome in outcomes if outcome.repaired and outcome.rule_id not in remaining
            ]
            if confirmed and not (after - previous) and _storefront_facts(html) == _storefront_facts(candidate):
                repaired_html = candidate
                violations = rechecked
                repaired_count = len(confirmed)
                avg_repair_latency_ms = repair_ms / repaired_count
                if stored_version:
                    response.headers[VERSION_HEADER] = store_bundle(candidate, repaired=True)
                for outcome in confirmed:
                    source = "reused" if outcome.rule_id in remembered else "deterministic"
                    learn_patch(html, outcome.rule_id, source)
                    repair_notes.append({"rule_id": outcome.rule_id, "source": source, "note": "Confirmed by browser re-audit"})
            else:
                repair_notes.append({"rule_id": "repair", "source": "manual", "note": "Candidate did not preserve the verified page"})

    critical = sum(v.severity == "critical" for v in violations)
    passed = critical == 0
    status = "REPAIRED" if passed and repaired_count else "PASSED" if passed else "FAILED"
    elapsed = round((time.monotonic() - start) * 1000, 1)
    logger.info("qa version=%s status=%s critical=%d repaired=%d ms=%.1f", stored_version, status, critical, repaired_count, elapsed)
    return QaRunResponse(
        qa_report=QaReportOut(
            passed=passed,
            pass_rule="no-critical",
            total_violations=len(violations),
            critical_violations=critical,
            repaired_count=repaired_count,
            avg_repair_latency_ms=avg_repair_latency_ms,
            violations=[QaViolationOut(**violation.to_api_dict()) for violation in violations],
            repair_notes=repair_notes,
            elapsed_ms=elapsed,
        ),
        status=status,
        repaired_html=repaired_html,
    )
