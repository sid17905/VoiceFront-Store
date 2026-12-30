"""Persist verified, reusable repair patterns using the existing QA SQLite file."""

from __future__ import annotations

import hashlib
import sqlite3

from bs4 import BeautifulSoup

from core.detect_engine import Violation
from core.history import _connect, record_fix
from core.repair_engine import FIXERS

PATCH_REVISION = "1"


def _signature(html: str) -> str:
    document = BeautifulSoup(html, "html.parser")
    # Only structure is stored. Page copy and personal data are omitted.
    tags = ",".join(str(tag.name) for tag in document.find_all())
    return hashlib.sha256(f"{PATCH_REVISION}:{tags}".encode()).hexdigest()


def _patterns(connection: sqlite3.Connection) -> None:
    connection.execute(
        "CREATE TABLE IF NOT EXISTS verified_patches ("
        "signature TEXT NOT NULL, rule_id TEXT NOT NULL, uses INTEGER NOT NULL DEFAULT 0,"
        "PRIMARY KEY (signature, rule_id))"
    )


def recalled_patches(html: str, rules: set[str]) -> set[str]:
    try:
        with _connect() as connection:
            _patterns(connection)
            rows = connection.execute(
                "SELECT rule_id FROM verified_patches WHERE signature = ?", (_signature(html),),
            )
            return {row[0] for row in rows if row[0] in rules and row[0] in FIXERS}
    except (sqlite3.Error, OSError):
        return set()


def learn_patch(html: str, rule_id: str, source: str) -> None:
    if rule_id not in FIXERS:
        return
    try:
        with _connect() as connection:
            _patterns(connection)
            connection.execute(
                "INSERT INTO verified_patches (signature, rule_id, uses) VALUES (?, ?, ?) "
                "ON CONFLICT(signature, rule_id) DO UPDATE SET uses = uses + excluded.uses",
                (_signature(html), rule_id, int(source == "reused")),
            )
    except (sqlite3.Error, OSError):
        return
    record_fix(rule_id, source)


def vectorize_rule(repaired_violation: Violation) -> None:
    """Record a confirmed legacy result when no document fingerprint is available."""
    if repaired_violation.was_repaired and repaired_violation.rule_id in FIXERS:
        record_fix(repaired_violation.rule_id, repaired_violation.repair_source or "deterministic")


def vectorize_rules(repaired_violations: list[Violation]) -> None:
    for violation in repaired_violations:
        vectorize_rule(violation)
