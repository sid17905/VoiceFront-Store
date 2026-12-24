# Daily Execution Sheet — Sarvesh

**Wednesday, 6 January 2027**  
**Phase:** Phase 5 - Final Verification and Handover  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-12` — Final QA/publish regression and release readiness confirmation  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Final regression, rehearsal, documentation and sign-off.

## Daily Objective

Confirm final QA, repair, publish gate and infrastructure readiness for handover.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 6 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 5 - Final Verification and Handover |
| Task ID | `SAR-12` |
| Task title | Final QA/publish regression and release readiness confirmation |
| Module | M11 Release |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.

1. Run QA and publish suites.
2. Run available browser E2E and Compose config check.
3. Verify repair and publication blockers unchanged.
4. Record final evidence and blockers.

## Exact Relevant File Paths

- `services/qa-service/tests`
- `services/publish-service/tests`
- `infra/docker/docker-compose.dev.yml`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Final QA/publish regression`
- `Release readiness check`

## Dependencies

- SAR-11
- SID-11
- DHI-11
- AAY-11

## Potential Failures to Check Before Starting

- Environment prevents browser proof
- Live AWS not approved
- Final regression appears late

## Integration Requirements

M5 final release evidence.

Siddhesh records the final sign-off decision.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-12` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M11 Release. Title: Final QA/publish regression and release readiness confirmation.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/tests, services/publish-service/tests, infra/docker/docker-compose.dev.yml, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Final QA/publish regression, Release readiness check.

Implement the following:
1. Run QA and publish suites.
2. Run available browser E2E and Compose config check.
3. Verify repair and publication blockers unchanged.
4. Record final evidence and blockers.

Expected behavior: Confirm final QA, repair, publish gate and infrastructure readiness for handover. Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Environment prevents browser proof
- Live AWS not approved
- Final regression appears late

Testing requirements:
- QA service pytest
- Publish service pytest
- Browser E2E when environment permits
- Compose config validation

Acceptance criteria:
- All runnable checks have recorded outcomes
- No failed bundle can publish
- Unavailable live checks are explicit blockers

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-12` owned by Sarvesh.
Title: Final QA/publish regression and release readiness confirmation (module M11 Release).

Inspect the implementation in these files:
- services/qa-service/tests
- services/publish-service/tests
- infra/docker/docker-compose.dev.yml
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Browser E2E when environment permits
- Compose config validation

Acceptance criteria to verify:
- All runnable checks have recorded outcomes
- No failed bundle can publish
- Unavailable live checks are explicit blockers

Failure modes to probe:
- Environment prevents browser proof
- Live AWS not approved
- Final regression appears late

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final QA/publish evidence
- Release readiness note

## Acceptance Criteria

- All runnable checks have recorded outcomes
- No failed bundle can publish
- Unavailable live checks are explicit blockers

## Testing Requirements

- QA service pytest
- Publish service pytest
- Browser E2E when environment permits
- Compose config validation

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
