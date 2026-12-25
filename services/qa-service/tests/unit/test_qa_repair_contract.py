from unittest.mock import patch

from fastapi import Response

from common_utils.bundles import VERSION_HEADER
from core.detect_engine import Violation
from core.repair_engine import RepairOutcome, repair_document
from routers.qa import QaRunRequest, run_qa


def _violation(rule_id: str, severity: str = "critical") -> Violation:
    return Violation(rule_id=rule_id, severity=severity, viewport_width=320)


def test_repair_document_keeps_unsupported_repairs_manual():
    html = "<html><body><p>Tea Rs 20</p></body></html>"
    repaired, outcomes = repair_document(html, ["wcag-2.2-aa-contrast-001", "unknown-rule"])
    assert repaired == html
    assert [outcome.repair_source for outcome in outcomes] == ["manual", "manual"]
    assert all(not outcome.repaired for outcome in outcomes)


def test_repair_document_preserves_storefront_copy_and_links():
    html = (
        '<html lang="en"><head><title>Shop</title></head><body><main>'
        '<p>Tea Rs 20</p><a href="https://wa.me/919999999999">WhatsApp</a>'
        '<img src="x.png"></main></body></html>'
    )
    repaired, outcomes = repair_document(html, ["wcag-2.2-aa-alt-text-001"])
    assert outcomes[0].repaired is True
    assert "Tea Rs 20" in repaired
    assert "https://wa.me/919999999999" in repaired
    assert 'alt="Product image"' in repaired


def test_run_qa_reaudits_and_stores_only_confirmed_repair(monkeypatch, tmp_path):
    html = '<html lang="en"><head><title>Shop</title></head><body><main><img src="x.png"></main></body></html>'
    candidate = html.replace("<img src=\"x.png\">", '<img src="x.png" alt="Product image">')
    stored = []

    monkeypatch.setenv("QA_HISTORY_PATH", str(tmp_path / "qa.db"))
    monkeypatch.setattr("routers.qa._load_bundle_html", lambda version_id: html)
    monkeypatch.setattr("routers.qa.detect_violations", lambda content, rules=None: [_violation("wcag-2.2-aa-alt-text-001")] if content == html else [])
    monkeypatch.setattr("routers.qa.recalled_patches", lambda content, rules: set())
    monkeypatch.setattr("routers.qa.repair_document", lambda content, rules, preferred=None: (candidate, [RepairOutcome("wcag-2.2-aa-alt-text-001", "deterministic", True, "applied")]))
    monkeypatch.setattr("routers.qa.learn_patch", lambda *args, **kwargs: None)
    monkeypatch.setattr("routers.qa.store_bundle", lambda content, repaired=False: stored.append((content, repaired)) or "repaired-version")

    response = Response()
    result = run_qa(QaRunRequest(version_id="original-version", auto_repair=True), response)

    assert result.qa_report.passed is True
    assert result.qa_report.repaired_count == 1
    assert response.headers[VERSION_HEADER] == "repaired-version"
    assert stored == [(candidate, True)]


def test_run_qa_rejects_repair_when_reaudit_finds_new_finding(monkeypatch):
    html = '<html lang="en"><head><title>Shop</title></head><body><main><img src="x.png"></main></body></html>'
    candidate = html.replace("<img src=\"x.png\">", '<img src="x.png" alt="Product image">')
    stored = []
    rechecks = iter([[_violation("wcag-2.2-aa-alt-text-001")], [_violation("structural-viewport-overflow-001")]])

    monkeypatch.setattr("routers.qa._load_bundle_html", lambda version_id: html)
    monkeypatch.setattr("routers.qa.detect_violations", lambda content, rules=None: next(rechecks))
    monkeypatch.setattr("routers.qa.recalled_patches", lambda content, rules: set())
    monkeypatch.setattr("routers.qa.repair_document", lambda content, rules, preferred=None: (candidate, [RepairOutcome("wcag-2.2-aa-alt-text-001", "deterministic", True, "applied")]))
    monkeypatch.setattr("routers.qa.learn_patch", lambda *args, **kwargs: None)
    monkeypatch.setattr("routers.qa.store_bundle", lambda content, repaired=False: stored.append(content) or "should-not-store")

    response = Response()
    result = run_qa(QaRunRequest(version_id="original-version", auto_repair=True), response)

    assert result.qa_report.repaired_count == 0
    assert VERSION_HEADER not in response.headers
    assert stored == []
    assert any(note["source"] == "manual" for note in result.qa_report.repair_notes)
