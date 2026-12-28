"""Q7/Q8 — SORT ranking and the learned-fix store."""
from __future__ import annotations

import sqlite3

from core import history
from core.learn_engine import learn_patch, recalled_patches
from core.sort_engine import rank_failure_risk, risk_scores


def test_record_and_load_history(tmp_path):
    db = tmp_path / "h.db"
    history.record_violations(["a", "a", "b"], path=db)
    history.record_violations(["b"], path=db)
    assert history.load_history(path=db) == {"a": 2, "b": 2}


def test_history_missing_db_is_empty(tmp_path):
    assert history.load_history(path=tmp_path / "nope.db") == {}


def test_record_fix_increments(tmp_path):
    db = tmp_path / "f.db"
    history.record_fix("alt", "deterministic", path=db)
    history.record_fix("alt", "deterministic", path=db)
    assert history.known_fixes(path=db) == {"alt": 2}


def test_fix_store_keeps_sources_separate(tmp_path):
    db = tmp_path / "f.db"
    history.record_fix("alt", "deterministic", path=db)
    history.record_fix("alt", "llm", path=db)
    assert history.known_fixes(path=db) == {"alt": 2}


def test_ranking_uses_history():
    rules = [{"rule_id": "rare"}, {"rule_id": "common"}, {"rule_id": "never"}]
    ranked = rank_failure_risk(rules, {"common": 10, "rare": 2})
    assert [r["rule_id"] for r in ranked] == ["common", "rare", "never"]
    assert risk_scores(rules, {"common": 10})["common"] == 10


def test_history_survives_reconnect(tmp_path):
    db = tmp_path / "h.db"
    history.record_violations(["x"], path=db)
    # A second connection sees the committed row.
    with sqlite3.connect(str(db)) as conn:
        count = conn.execute("SELECT COUNT(*) FROM rule_failures").fetchone()[0]
    assert count == 1


def test_corrupt_database_does_not_crash_history_or_learning(tmp_path, monkeypatch):
    corrupt = tmp_path / "corrupt.db"
    corrupt.write_bytes(b"not a sqlite database")
    monkeypatch.setenv("QA_HISTORY_PATH", str(corrupt))

    assert history.load_history() == {}
    history.record_violations(["rule-a"])
    history.record_fix("rule-a", "deterministic")
    assert history.known_fixes() == {}
    assert recalled_patches("<html></html>", {"wcag-2.2-aa-alt-text-001"}) == set()
    learn_patch("<html><body><img></body></html>", "wcag-2.2-aa-alt-text-001", "deterministic")


def test_unwritable_database_path_does_not_crash_history(tmp_path, monkeypatch):
    blocker = tmp_path / "not-a-directory"
    blocker.write_text("occupied", encoding="utf-8")
    monkeypatch.setenv("QA_HISTORY_PATH", str(blocker / "history.db"))

    assert history.load_history() == {}
    history.record_violations(["rule-a"])
    history.record_fix("rule-a", "deterministic")
    assert history.known_fixes() == {}
    assert recalled_patches("<html></html>", {"wcag-2.2-aa-alt-text-001"}) == set()


def test_locked_database_does_not_crash_history(tmp_path, monkeypatch):
    db = tmp_path / "locked.db"
    history.record_violations(["seed"], path=db)
    real_connect = sqlite3.connect

    def connect_without_wait(*args, **kwargs):
        kwargs["timeout"] = 0
        return real_connect(*args, **kwargs)

    monkeypatch.setattr(sqlite3, "connect", connect_without_wait)
    locker = sqlite3.connect(str(db))
    locker.execute("BEGIN EXCLUSIVE")
    try:
        history.record_violations(["blocked"], path=db)
        assert history.load_history(path=db) == {}
    finally:
        locker.rollback()
        locker.close()


def test_recalled_patches_only_returns_supported_requested_fixes(tmp_path, monkeypatch):
    db = tmp_path / "learn.db"
    monkeypatch.setenv("QA_HISTORY_PATH", str(db))
    html = '<html><body><img src="x"></body></html>'

    learn_patch(html, "wcag-2.2-aa-alt-text-001", "deterministic")
    learn_patch(html, "unsupported-rule", "deterministic")

    assert recalled_patches(html, {"wcag-2.2-aa-alt-text-001", "unsupported-rule"}) == {
        "wcag-2.2-aa-alt-text-001"
    }
    assert recalled_patches(html, {"unsupported-rule"}) == set()


def test_stale_unsupported_rows_in_patch_table_are_never_reused(tmp_path, monkeypatch):
    db = tmp_path / "learn.db"
    monkeypatch.setenv("QA_HISTORY_PATH", str(db))
    html = '<html><body><img src="x"></body></html>'
    learn_patch(html, "wcag-2.2-aa-alt-text-001", "deterministic")

    with sqlite3.connect(str(db)) as connection:
        connection.execute(
            "INSERT INTO verified_patches (signature, rule_id, uses) VALUES (?, ?, ?)",
            ("stale-signature", "unsupported-rule", 99),
        )

    assert recalled_patches(html, {"unsupported-rule"}) == set()
    assert recalled_patches(html, {"wcag-2.2-aa-alt-text-001"}) == {
        "wcag-2.2-aa-alt-text-001"
    }


def test_ranking_stays_stable_on_tied_history_and_handles_bad_values():
    rules = [{"rule_id": "first"}, {"rule_id": "second"}, {"rule_id": "third"}]
    assert [r["rule_id"] for r in rank_failure_risk(rules, {"first": 2, "second": 2})] == [
        "first",
        "second",
        "third",
    ]
    assert risk_scores(rules, {"third": 4}) == {"first": 0, "second": 0, "third": 4}
