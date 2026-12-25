"""
Per testing.md: unit tests use mocked I/O -- no real Whisper call, no real
Playwright render. A FakePage stands in for playwright.sync_api.Page so
_run_axe() / _run_custom_checks() can be exercised without a real browser or
a real axe-core install.

Real end-to-end rendering against the seed fixtures (fixture-good.html,
fixture-bad.html) belongs in tests/integration/ -- see test_detect_integration.py
-- since that genuinely needs Playwright's Chromium + a real axe-core build.
"""

from unittest.mock import MagicMock, patch

import core.detect_engine as detect_engine
from core.detect_engine import (
    _install_resource_policy,
    _run_axe,
    _run_custom_checks,
    load_rules,
)


class FakePage:
    """Minimal stand-in for playwright.sync_api.Page."""

    def __init__(self, evaluate_fn):
        self._evaluate_fn = evaluate_fn
        self.added_scripts = []

    def add_script_tag(self, path=None, content=None):
        self.added_scripts.append(path or content)

    def evaluate(self, js, *args):
        return self._evaluate_fn(js, *args)


class FakeRoute:
    def __init__(self, url):
        self.request = type("Request", (), {"url": url})()
        self.result = None

    def continue_(self):
        self.result = "continued"

    def abort(self):
        self.result = "aborted"


class FakeResourcePage(FakePage):
    def __init__(self):
        super().__init__(lambda js, *args: False)
        self.route_pattern = None
        self.route_handler = None

    def route(self, pattern, handler):
        self.route_pattern = pattern
        self.route_handler = handler


def test_run_axe_maps_axe_results_to_our_rule_ids(tmp_path, monkeypatch):
    rules = load_rules()

    # Pretend axe-core is installed so _run_axe doesn't short-circuit.
    fake_axe_path = tmp_path / "axe.min.js"
    fake_axe_path.write_text("/* fake axe-core */")
    monkeypatch.setattr(detect_engine, "AXE_CORE_JS_PATH", fake_axe_path)

    def fake_evaluate(js, *args):
        # Simulate axe.run() returning one real violation: color-contrast
        return {
            "violations": [
                {"id": "color-contrast", "nodes": [{}, {}]},
                {"id": "some-axe-rule-we-do-not-track", "nodes": [{}]},
            ]
        }

    page = FakePage(fake_evaluate)
    found = _run_axe(page, rules)

    assert len(found) == 1  # the untracked axe rule must be filtered out
    assert found[0]["rule_id"] == "wcag-2.2-aa-contrast-001"
    assert found[0]["severity"] == "critical"
    assert found[0]["detail"]["nodes"] == 2


def test_run_custom_checks_detects_overflow_and_console_errors():
    rules = load_rules()

    def fake_evaluate(js, *args):
        if "scrollWidth" in js:
            return True  # simulate horizontal overflow
        return False  # every other custom check passes

    page = FakePage(fake_evaluate)
    console_errors = ["TypeError: something broke"]

    found = _run_custom_checks(page, rules, console_errors)
    found_ids = {f["rule_id"] for f in found}

    assert "structural-viewport-overflow-001" in found_ids
    assert "structural-console-error-001" in found_ids
    # a check that returned False should not appear
    assert "structural-duplicate-id-001" not in found_ids


def test_run_custom_checks_clean_page_has_no_violations():
    rules = load_rules()
    page = FakePage(lambda js, *args: False)
    found = _run_custom_checks(page, rules, console_errors=[])
    assert found == []


def test_resource_policy_blocks_external_and_allows_inline_resources():
    page = FakeResourcePage()
    blocked = []
    _install_resource_policy(page, blocked)

    external = FakeRoute("https://example.invalid/image.png")
    inline = FakeRoute("data:image/png;base64,AAAA")
    page.route_handler(external)
    page.route_handler(inline)

    assert page.route_pattern == "**/*"
    assert external.result == "aborted"
    assert inline.result == "continued"
    assert blocked == ["https://example.invalid/image.png"]


def test_detect_violations_raises_qa_violation_error_on_playwright_crash():
    with patch("core.detect_engine.sync_playwright", side_effect=RuntimeError("boom")):
        try:
            detect_engine.detect_violations("<html></html>")
            assert False, "expected QaViolationError"
        except Exception as exc:
            assert exc.__class__.__name__ == "QaViolationError"


def _fake_playwright_module(page):
    browser = MagicMock()
    browser.new_page.return_value = page
    chromium = MagicMock()
    chromium.launch.return_value = browser
    playwright = MagicMock()
    playwright.chromium = chromium
    context = MagicMock()
    context.__enter__.return_value = playwright
    context.__exit__.return_value = False
    return context, chromium


def test_detect_violations_uses_default_browser_when_channel_is_unset(monkeypatch):
    page = MagicMock()
    context, chromium = _fake_playwright_module(page)
    monkeypatch.delenv("QA_CHROMIUM_CHANNEL", raising=False)
    monkeypatch.setattr(detect_engine, "sync_playwright", lambda: context)
    monkeypatch.setattr(detect_engine, "load_rules", lambda *args, **kwargs: [])
    monkeypatch.setattr(detect_engine, "_run_axe", lambda page, rules: [])
    monkeypatch.setattr(detect_engine, "_run_custom_checks", lambda page, rules, errors: [])

    detect_engine.detect_violations("<html></html>", viewport_widths=[320])

    chromium.launch.assert_called_once_with()


def test_detect_violations_uses_configured_chromium_channel(monkeypatch):
    page = MagicMock()
    context, chromium = _fake_playwright_module(page)
    monkeypatch.setenv("QA_CHROMIUM_CHANNEL", "chrome")
    monkeypatch.setattr(detect_engine, "sync_playwright", lambda: context)
    monkeypatch.setattr(detect_engine, "load_rules", lambda *args, **kwargs: [])
    monkeypatch.setattr(detect_engine, "_run_axe", lambda page, rules: [])
    monkeypatch.setattr(detect_engine, "_run_custom_checks", lambda page, rules, errors: [])

    detect_engine.detect_violations("<html></html>", viewport_widths=[320])

    chromium.launch.assert_called_once_with(channel="chrome")


def test_detect_violations_surfaces_unavailable_browser_channel(monkeypatch):
    context, chromium = _fake_playwright_module(MagicMock())
    chromium.launch.side_effect = RuntimeError("Chromium distribution 'missing' is not found")
    monkeypatch.setenv("QA_CHROMIUM_CHANNEL", "missing")
    monkeypatch.setattr(detect_engine, "sync_playwright", lambda: context)
    monkeypatch.setattr(detect_engine, "load_rules", lambda *args, **kwargs: [])

    try:
        detect_engine.detect_violations("<html></html>", viewport_widths=[320])
        assert False, "expected QaViolationError"
    except detect_engine.QaViolationError as exc:
        assert exc.error_code == "QA_DETECT_PIPELINE_FAILURE"
        assert exc.message == "The browser audit could not complete."
