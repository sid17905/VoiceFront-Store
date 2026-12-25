# Daily Execution Sheet — Sarvesh

**Monday, 4 January 2027**  
**Phase:** Phase 3 - Hardening and Integration Increment 2  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-10` — Integrated browser/failure-path verification and final QA report  
**Priority / effort / status:** P0 / 7h / NOT STARTED

> Daily note: Saturday focused on browser E2E, security regression and latency.

## Daily Objective

Re-run browser and failure checks after fixes and produce the final QA evidence package.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 4 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `SAR-10` |
| Task title | Integrated browser/failure-path verification and final QA report |
| Module | M09/M05 |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.

1. Run QA/publish unit and integration suites.
2. Run browser matrix and E2E with approved environment.
3. Repeat failed cases once and capture logs.
4. Record final QA report and blocker classification.

## Exact Relevant File Paths

- `tests/e2e/test_versioned_publish.py`
- `services/qa-service/tests`
- `services/publish-service/tests`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `detect_violations()`
- `repair_document()`
- `publish()`
- `Browser pipeline tests`

## Dependencies

- SID-07
- SID-09
- SAR-07
- DHI-07

## Potential Failures to Check Before Starting

- External network dependency remains
- Browser mismatch
- Intermittent timeout
- Late changes alter QA behavior

## Integration Requirements

M3 hardening gate with Siddhesh.

SAR-11 resolves carried QA/publish defects.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-10` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M09/M05. Title: Integrated browser/failure-path verification and final QA report.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: tests/e2e/test_versioned_publish.py, services/qa-service/tests, services/publish-service/tests, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: detect_violations(), repair_document(), publish(), Browser pipeline tests.

Implement the following:
1. Run QA/publish unit and integration suites.
2. Run browser matrix and E2E with approved environment.
3. Repeat failed cases once and capture logs.
4. Record final QA report and blocker classification.

Expected behavior: Re-run browser and failure checks after fixes and produce the final QA evidence package. Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- External network dependency remains
- Browser mismatch
- Intermittent timeout
- Late changes alter QA behavior

Testing requirements:
- QA service pytest
- Publish service pytest
- Browser E2E and matrix tests

Acceptance criteria:
- Pass/fail counts match commands
- Environment failures are distinct from product failures
- No critical violation is ignored by the no-critical gate

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-10` owned by Sarvesh.
Title: Integrated browser/failure-path verification and final QA report (module M09/M05).

Inspect the implementation in these files:
- tests/e2e/test_versioned_publish.py
- services/qa-service/tests
- services/publish-service/tests
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Browser E2E and matrix tests

Acceptance criteria to verify:
- Pass/fail counts match commands
- Environment failures are distinct from product failures
- No critical violation is ignored by the no-critical gate

Failure modes to probe:
- External network dependency remains
- Browser mismatch
- Intermittent timeout
- Late changes alter QA behavior

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final QA evidence package
- Updated blocker classifications

## Acceptance Criteria

- Pass/fail counts match commands
- Environment failures are distinct from product failures
- No critical violation is ignored by the no-critical gate

## Testing Requirements

- QA service pytest
- Publish service pytest
- Browser E2E and matrix tests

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
