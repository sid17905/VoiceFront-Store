# Daily Execution Sheet — Sarvesh

**Tuesday, 29 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-05` — SORT/LEARN SQLite verification and publish configuration validation  
**Priority / effort / status:** P1 / 6h / NOT STARTED

> Daily note: Begin cross-module integration.

## Daily Objective

Confirm persistence behavior and fail-closed publish configuration.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 29 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-05` |
| Task title | SORT/LEARN SQLite verification and publish configuration validation |
| Module | M05/M06 |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.

1. Run history/SORT/LEARN tests.
2. Inspect schema and write ownership.
3. Test missing publish environment configuration.
4. Record storage boundaries and failures.

## Exact Relevant File Paths

- `services/qa-service/core/history.py`
- `services/qa-service/core/sort_engine.py`
- `services/qa-service/core/learn_engine.py`
- `services/publish-service/core/s3_uploader.py`
- `services/publish-service/routers/publish.py`

## Functions and Modules Involved

- `rank_failure_risk()`
- `record_violations()`
- `recalled_patches()`
- `learn_patch()`
- `publish()`

## Dependencies

- SAR-04
- SID-06

## Potential Failures to Check Before Starting

- SQLite path not writable
- Concurrent writes lock database
- Missing PUBLISH_DOMAIN bypasses check
- Stale learned patch reused incorrectly

## Integration Requirements

Coordinates with Siddhesh's persistence scope decision.

SAR-06 confirms prefix isolation and invalidation behavior.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-05` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06. Title: SORT/LEARN SQLite verification and publish configuration validation.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/core/history.py, services/qa-service/core/sort_engine.py, services/qa-service/core/learn_engine.py, services/publish-service/core/s3_uploader.py, services/publish-service/routers/publish.py.
Relevant functions/modules: rank_failure_risk(), record_violations(), recalled_patches(), learn_patch(), publish().

Implement the following:
1. Run history/SORT/LEARN tests.
2. Inspect schema and write ownership.
3. Test missing publish environment configuration.
4. Record storage boundaries and failures.

Expected behavior: Confirm persistence behavior and fail-closed publish configuration. Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- SQLite path not writable
- Concurrent writes lock database
- Missing PUBLISH_DOMAIN bypasses check
- Stale learned patch reused incorrectly

Testing requirements:
- QA service pytest
- Publish service pytest
- Focused missing-config tests

Acceptance criteria:
- History failures do not crash QA
- Reuse only applies supported fixes
- Incomplete publish configuration fails closed

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-05` owned by Sarvesh.
Title: SORT/LEARN SQLite verification and publish configuration validation (module M05/M06).

Inspect the implementation in these files:
- services/qa-service/core/history.py
- services/qa-service/core/sort_engine.py
- services/qa-service/core/learn_engine.py
- services/publish-service/core/s3_uploader.py
- services/publish-service/routers/publish.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Focused missing-config tests

Acceptance criteria to verify:
- History failures do not crash QA
- Reuse only applies supported fixes
- Incomplete publish configuration fails closed

Failure modes to probe:
- SQLite path not writable
- Concurrent writes lock database
- Missing PUBLISH_DOMAIN bypasses check
- Stale learned patch reused incorrectly

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- SQLite persistence evidence
- Publish configuration test matrix

## Acceptance Criteria

- History failures do not crash QA
- Reuse only applies supported fixes
- Incomplete publish configuration fails closed

## Testing Requirements

- QA service pytest
- Publish service pytest
- Focused missing-config tests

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
