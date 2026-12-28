import pytest

import core.detect_engine as detect_engine
from core.detect_engine import load_rules, _CUSTOM_CHECK_JS


def test_loads_between_15_and_20_rules():
    rules = load_rules()
    assert 15 <= len(rules) <= 20


def test_every_rule_has_required_fields():
    rules = load_rules()
    for r in rules:
        assert "rule_id" in r
        assert "category" in r
        assert "check" in r
        assert "severity" in r
        assert r["severity"] in ("critical", "major", "minor")
        assert r["category"] in ("accessibility", "structural")


def test_rule_ids_are_unique():
    rules = load_rules()
    ids = [r["rule_id"] for r in rules]
    assert len(ids) == len(set(ids))


def test_axe_rules_declare_axe_rule_id():
    rules = load_rules()
    for r in rules:
        if r.get("engine") == "axe-core":
            assert "axe_rule_id" in r, f"{r['rule_id']} missing axe_rule_id"


def test_implemented_custom_checks_have_js_or_are_console_check():
    rules = load_rules()
    for r in rules:
        if r.get("engine") == "custom":
            assert (
                r["check"] in _CUSTOM_CHECK_JS
                or r["check"] == "no_console_or_page_errors"
            ), f"{r['rule_id']} has no implementation in detect_engine.py"


def test_active_rule_inventory_is_19_and_every_rule_maps_to_an_engine():
    rules = load_rules()
    assert len(rules) == 19
    axe_rules = [r for r in rules if r.get("engine") == "axe-core"]
    custom_rules = [r for r in rules if r.get("engine") == "custom"]
    assert len(axe_rules) == 10
    assert len(custom_rules) == 9
    assert len({r["axe_rule_id"] for r in axe_rules}) == len(axe_rules)
    assert all(r.get("rule_id") and r.get("engine") in {"axe-core", "custom"} for r in rules)


def test_unknown_custom_check_fails_closed():
    page = type("Page", (), {"evaluate": lambda self, *args: False})()
    rule = {
        "rule_id": "structural-unknown-001",
        "engine": "custom",
        "check": "not_implemented",
        "severity": "major",
    }
    with pytest.raises(detect_engine.QaViolationError) as error:
        detect_engine._run_custom_checks(page, [rule], [])
    assert error.value.error_code == "QA_RULE_NOT_IMPLEMENTED"
