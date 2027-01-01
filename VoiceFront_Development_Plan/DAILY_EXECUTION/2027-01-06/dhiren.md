# Daily Execution Sheet — Dhiren

**Wednesday, 6 January 2027**  
**Phase:** Phase 5 - Final Verification and Handover  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-12` — Final layout/Flutter regression and rehearsal support  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Final regression, rehearsal, documentation and sign-off.

## Daily Objective

Provide final client/layout evidence and run the demo client path during rehearsal.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 6 January 2027 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 5 - Final Verification and Handover |
| Task ID | `DHI-12` |
| Task title | Final layout/Flutter regression and rehearsal support |
| Module | M11 Release |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.

1. Run layout tests and render matrix.
2. Run Flutter analyze/test/build if available.
3. Perform rehearsal path with current backend.
4. Record outcomes and remaining blockers.

## Exact Relevant File Paths

- `services/layout-service/tests`
- `voicefront/lib`
- `voicefront/test`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Final layout regression`
- `Client rehearsal`

## Dependencies

- DHI-11
- SID-11
- AAY-11
- SAR-11

## Potential Failures to Check Before Starting

- Device/toolchain unavailable
- Backend not running
- Late UI regression

## Integration Requirements

M5 final release evidence.

Siddhesh records the final sign-off decision.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-12` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M11 Release. Title: Final layout/Flutter regression and rehearsal support.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service/tests, voicefront/lib, voicefront/test, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Final layout regression, Client rehearsal.

Implement the following:
1. Run layout tests and render matrix.
2. Run Flutter analyze/test/build if available.
3. Perform rehearsal path with current backend.
4. Record outcomes and remaining blockers.

Expected behavior: Provide final client/layout evidence and run the demo client path during rehearsal. Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Device/toolchain unavailable
- Backend not running
- Late UI regression

Testing requirements:
- Layout service pytest
- Layout/root rendering tests
- Flutter checks when available

Acceptance criteria:
- Results are measured
- Unavailable checks are explicit
- Demo client path works or blocker is documented

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-12` owned by Dhiren.
Title: Final layout/Flutter regression and rehearsal support (module M11 Release).

Inspect the implementation in these files:
- services/layout-service/tests
- voicefront/lib
- voicefront/test
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- Layout service pytest
- Layout/root rendering tests
- Flutter checks when available

Acceptance criteria to verify:
- Results are measured
- Unavailable checks are explicit
- Demo client path works or blocker is documented

Failure modes to probe:
- Device/toolchain unavailable
- Backend not running
- Late UI regression

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final layout/client evidence
- Rehearsal notes

## Acceptance Criteria

- Results are measured
- Unavailable checks are explicit
- Demo client path works or blocker is documented

## Testing Requirements

- Layout service pytest
- Layout/root rendering tests
- Flutter checks when available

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
