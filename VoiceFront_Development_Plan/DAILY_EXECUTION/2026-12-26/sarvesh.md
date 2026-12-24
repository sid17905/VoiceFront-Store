# Daily Execution Sheet — Sarvesh

**Saturday, 26 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-03` — QA rule coverage audit and decision on rule-count scope  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: No holiday was confirmed; treat as a working day with a compressed integration window.

## Daily Objective

Verify all 19 current rules and decide whether expansion toward the abstract target is required now.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 26 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SAR-03` |
| Task title | QA rule coverage audit and decision on rule-count scope |
| Module | M05 QA |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.

1. Map rule IDs to implementation.
2. Confirm no rule is silently unimplemented.
3. Run fixture audits and group findings.
4. Record scope decision and expand only if explicitly required.

## Exact Relevant File Paths

- `data/constraint-rules`
- `services/qa-service/core/detect_engine.py`
- `services/qa-service/tests/unit/test_rules.py`
- `docs/results.md`

## Functions and Modules Involved

- `load_rules()`
- `_run_axe()`
- `_run_custom_checks()`
- `detect_violations()`

## Dependencies

- SAR-02

## Potential Failures to Check Before Starting

- Unknown custom check silently skipped
- Rule mapping duplicate
- Fixture network issue changes counts
- 19 vs 50 scope confusion

## Integration Requirements

Informs SID-11 release metrics and acceptance criteria.

SAR-04 validates repair and byte-identical publish.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-03` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05 QA. Title: QA rule coverage audit and decision on rule-count scope.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: data/constraint-rules, services/qa-service/core/detect_engine.py, services/qa-service/tests/unit/test_rules.py, docs/results.md.
Relevant functions/modules: load_rules(), _run_axe(), _run_custom_checks(), detect_violations().

Implement the following:
1. Map rule IDs to implementation.
2. Confirm no rule is silently unimplemented.
3. Run fixture audits and group findings.
4. Record scope decision and expand only if explicitly required.

Expected behavior: Verify all 19 current rules and decide whether expansion toward the abstract target is required now. Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Unknown custom check silently skipped
- Rule mapping duplicate
- Fixture network issue changes counts
- 19 vs 50 scope confusion

Testing requirements:
- python -m pytest tests -q from services/qa-service
- Direct detector run on good/bad fixtures

Acceptance criteria:
- All active rule files map to an implementation
- No unimplemented rule is counted as passing
- Rule-count gap is documented honestly

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-03` owned by Sarvesh.
Title: QA rule coverage audit and decision on rule-count scope (module M05 QA).

Inspect the implementation in these files:
- data/constraint-rules
- services/qa-service/core/detect_engine.py
- services/qa-service/tests/unit/test_rules.py
- docs/results.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/qa-service
- Direct detector run on good/bad fixtures

Acceptance criteria to verify:
- All active rule files map to an implementation
- No unimplemented rule is counted as passing
- Rule-count gap is documented honestly

Failure modes to probe:
- Unknown custom check silently skipped
- Rule mapping duplicate
- Fixture network issue changes counts
- 19 vs 50 scope confusion

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Rule coverage matrix
- Scope decision
- Finding totals by viewport and severity

## Acceptance Criteria

- All active rule files map to an implementation
- No unimplemented rule is counted as passing
- Rule-count gap is documented honestly

## Testing Requirements

- python -m pytest tests -q from services/qa-service
- Direct detector run on good/bad fixtures

## End-of-Day Reporting Format

Submit this report at end of day:

- Completed tasks with task IDs and evidence:
- Incomplete tasks with reason and remaining work:
- Modified/added files:
- Tests executed and exact results:
- Commit or change reference, if available:
- Actual failures encountered:
- New findings or decisions needed:
- Blockers and affected tasks/owners:
- Carry-forward task IDs and proposed revised date:
- Next-day requirements and handoff notes:
