# Daily Execution Sheet — Sarvesh

**Thursday, 24 December 2026**  
**Phase:** Phase 0 - Mobilization and Baseline  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-01` — QA/publish baseline and browser dependency diagnosis  
**Priority / effort / status:** P0 / 2h / NOT STARTED

> Daily note: Kickoff and baseline day; establish evidence and blockers before feature work begins.

## Daily Objective

Record QA and publish baseline, including the exact browser/axe requirements.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 24 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 0 - Mobilization and Baseline |
| Task ID | `SAR-01` |
| Task title | QA/publish baseline and browser dependency diagnosis |
| Module | M05/M06 Baseline |
| Priority | P0 |
| Estimated effort | 2h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.

1. Run QA and publish service tests.
2. Check axe-core and browser availability.
3. Record the documented QA_CHROMIUM_CHANNEL path.
4. Log baseline blockers.

## Exact Relevant File Paths

- `services/qa-service/tests`
- `services/publish-service/tests`
- `services/qa-service/core/detect_engine.py`
- `tests/e2e/test_versioned_publish.py`
- `data/seed/rendered_bundles`

## Functions and Modules Involved

- `detect_violations()`
- `publish()`
- `_server_side_qa_passed_check()`

## Dependencies

- SID-01

## Potential Failures to Check Before Starting

- Playwright managed browser missing
- Chrome channel unavailable
- Axe-core path missing
- External resources in fixture delay load

## Integration Requirements

Supplies QA/publish baseline to integration track.

SAR-02 fixes deterministic fixture execution and verifies publish gate.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-01` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06 Baseline. Title: QA/publish baseline and browser dependency diagnosis.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/tests, services/publish-service/tests, services/qa-service/core/detect_engine.py, tests/e2e/test_versioned_publish.py, data/seed/rendered_bundles.
Relevant functions/modules: detect_violations(), publish(), _server_side_qa_passed_check().

Implement the following:
1. Run QA and publish service tests.
2. Check axe-core and browser availability.
3. Record the documented QA_CHROMIUM_CHANNEL path.
4. Log baseline blockers.

Expected behavior: Record QA and publish baseline, including the exact browser/axe requirements. Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Playwright managed browser missing
- Chrome channel unavailable
- Axe-core path missing
- External resources in fixture delay load

Testing requirements:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria:
- Tests and environment prerequisites are separated
- No browser failure is hidden
- No fixture or test assertion is weakened

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-01` owned by Sarvesh.
Title: QA/publish baseline and browser dependency diagnosis (module M05/M06 Baseline).

Inspect the implementation in these files:
- services/qa-service/tests
- services/publish-service/tests
- services/qa-service/core/detect_engine.py
- tests/e2e/test_versioned_publish.py
- data/seed/rendered_bundles

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria to verify:
- Tests and environment prerequisites are separated
- No browser failure is hidden
- No fixture or test assertion is weakened

Failure modes to probe:
- Playwright managed browser missing
- Chrome channel unavailable
- Axe-core path missing
- External resources in fixture delay load

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- QA/publish baseline note
- Browser dependency blocker list

## Acceptance Criteria

- Tests and environment prerequisites are separated
- No browser failure is hidden
- No fixture or test assertion is weakened

## Testing Requirements

- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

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
