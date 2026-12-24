# Daily Execution Sheet — Sarvesh

**Monday, 28 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-04` — Repair confirmation and byte-identical publication verification  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Saturday integration and verification day.

## Daily Objective

Prove that only re-audited repairs are stored and that publish uploads the exact stored version.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 28 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SAR-04` |
| Task title | Repair confirmation and byte-identical publication verification |
| Module | M05/M06 QA/Publish |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.

1. Run repair tests and inspect re-audit guard.
2. Test fact preservation and manual repair outcomes.
3. Verify repaired HTML gets a new stored version.
4. Compare uploaded bytes with audited artifact.

## Exact Relevant File Paths

- `services/qa-service/routers/qa.py`
- `services/qa-service/core/repair_engine.py`
- `services/qa-service/core/learn_engine.py`
- `services/publish-service/core/s3_uploader.py`
- `services/publish-service/tests/test_s3_uploader.py`

## Functions and Modules Involved

- `run_qa()`
- `repair_document()`
- `learn_patch()`
- `publish_storefront()`
- `upload_bundle()`

## Dependencies

- SAR-02
- SID-04

## Potential Failures to Check Before Starting

- Repair recheck count mismatch
- Learn writes failed patch
- S3 upload modifies bytes or metadata
- Stored version path collision

## Integration Requirements

M2 repair/publish checkpoint.

SAR-05 verifies SQLite history and publish configuration.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-04` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06 QA/Publish. Title: Repair confirmation and byte-identical publication verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/routers/qa.py, services/qa-service/core/repair_engine.py, services/qa-service/core/learn_engine.py, services/publish-service/core/s3_uploader.py, services/publish-service/tests/test_s3_uploader.py.
Relevant functions/modules: run_qa(), repair_document(), learn_patch(), publish_storefront(), upload_bundle().

Implement the following:
1. Run repair tests and inspect re-audit guard.
2. Test fact preservation and manual repair outcomes.
3. Verify repaired HTML gets a new stored version.
4. Compare uploaded bytes with audited artifact.

Expected behavior: Prove that only re-audited repairs are stored and that publish uploads the exact stored version. Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Repair recheck count mismatch
- Learn writes failed patch
- S3 upload modifies bytes or metadata
- Stored version path collision

Testing requirements:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria:
- Unconfirmed repairs are not counted
- Storefront facts are preserved
- Uploaded bytes equal audited bytes
- Failed QA never uploads

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-04` owned by Sarvesh.
Title: Repair confirmation and byte-identical publication verification (module M05/M06 QA/Publish).

Inspect the implementation in these files:
- services/qa-service/routers/qa.py
- services/qa-service/core/repair_engine.py
- services/qa-service/core/learn_engine.py
- services/publish-service/core/s3_uploader.py
- services/publish-service/tests/test_s3_uploader.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria to verify:
- Unconfirmed repairs are not counted
- Storefront facts are preserved
- Uploaded bytes equal audited bytes
- Failed QA never uploads

Failure modes to probe:
- Repair recheck count mismatch
- Learn writes failed patch
- S3 upload modifies bytes or metadata
- Stored version path collision

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Repair audit evidence
- Byte-identity test evidence
- Known repair limitations

## Acceptance Criteria

- Unconfirmed repairs are not counted
- Storefront facts are preserved
- Uploaded bytes equal audited bytes
- Failed QA never uploads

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
