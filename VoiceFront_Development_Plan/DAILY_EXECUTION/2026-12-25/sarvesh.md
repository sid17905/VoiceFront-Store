# Daily Execution Sheet — Sarvesh

**Friday, 25 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-02` — Deterministic browser fixture handling and publish QA gate  
**Priority / effort / status:** P0 / 7h / NOT STARTED

> Daily note: First full implementation day.

## Daily Objective

Prevent offline/external-resource hangs without weakening QA findings or publish fail-closed behavior.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 25 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SAR-02` |
| Task title | Deterministic browser fixture handling and publish QA gate |
| Module | M05/M06 QA/Publish |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.

1. Reproduce fixture timeout with no external network.
2. Add a bounded, explicit resource policy or timeout handling that still records a finding.
3. Add regression tests for external-resource failure.
4. Rerun QA, publish and browser E2E.

## Exact Relevant File Paths

- `services/qa-service/core/detect_engine.py`
- `services/qa-service/tests`
- `services/publish-service/routers/publish.py`
- `services/publish-service/tests`
- `tests/e2e/test_versioned_publish.py`

## Functions and Modules Involved

- `detect_violations()`
- `_run_axe()`
- `_run_custom_checks()`
- `_server_side_qa_passed_check()`
- `publish()`

## Dependencies

- SAR-01

## Potential Failures to Check Before Starting

- Blocking requests hides a real broken-image violation
- Timeout handling masks page errors
- Publish catches QA 500 incorrectly
- Fixture itself is edited contrary to invariants

## Integration Requirements

Critical for SID-07, SID-10 and DHI-07.

SAR-03 expands rule verification; SID-10 receives evidence.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-02` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06 QA/Publish. Title: Deterministic browser fixture handling and publish QA gate.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/core/detect_engine.py, services/qa-service/tests, services/publish-service/routers/publish.py, services/publish-service/tests, tests/e2e/test_versioned_publish.py.
Relevant functions/modules: detect_violations(), _run_axe(), _run_custom_checks(), _server_side_qa_passed_check(), publish().

Implement the following:
1. Reproduce fixture timeout with no external network.
2. Add a bounded, explicit resource policy or timeout handling that still records a finding.
3. Add regression tests for external-resource failure.
4. Rerun QA, publish and browser E2E.

Expected behavior: Prevent offline/external-resource hangs without weakening QA findings or publish fail-closed behavior. Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Blocking requests hides a real broken-image violation
- Timeout handling masks page errors
- Publish catches QA 500 incorrectly
- Fixture itself is edited contrary to invariants

Testing requirements:
- QA/publish service pytest suites
- RUN_BROWSER_PIPELINE=1 with approved browser channel

Acceptance criteria:
- Offline fixture run completes deterministically
- Broken/external resource violation remains visible
- Failed/ unavailable QA never uploads

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-02` owned by Sarvesh.
Title: Deterministic browser fixture handling and publish QA gate (module M05/M06 QA/Publish).

Inspect the implementation in these files:
- services/qa-service/core/detect_engine.py
- services/qa-service/tests
- services/publish-service/routers/publish.py
- services/publish-service/tests
- tests/e2e/test_versioned_publish.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA/publish service pytest suites
- RUN_BROWSER_PIPELINE=1 with approved browser channel

Acceptance criteria to verify:
- Offline fixture run completes deterministically
- Broken/external resource violation remains visible
- Failed/ unavailable QA never uploads

Failure modes to probe:
- Blocking requests hides a real broken-image violation
- Timeout handling masks page errors
- Publish catches QA 500 incorrectly
- Fixture itself is edited contrary to invariants

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Deterministic QA fixture handling
- Regression tests
- Verified publish gate matrix

## Acceptance Criteria

- Offline fixture run completes deterministically
- Broken/external resource violation remains visible
- Failed/ unavailable QA never uploads

## Testing Requirements

- QA/publish service pytest suites
- RUN_BROWSER_PIPELINE=1 with approved browser channel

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
