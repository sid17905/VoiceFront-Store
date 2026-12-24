# Daily Execution Sheet — Sarvesh

**Wednesday, 30 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-06` — Repair-learning scope decision and S3/CloudFront safety verification  
**Priority / effort / status:** P1 / 6h / NOT STARTED

> Daily note: Continue multilingual, persistence-decision and client work.

## Daily Objective

Close the FAISS/CodeBERT decision and verify publish prefix/invalidation behavior without live AWS.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 30 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-06` |
| Task title | Repair-learning scope decision and S3/CloudFront safety verification |
| Module | M05/M06 |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.

1. Review prefix and version validation tests.
2. Verify invalidation poll timeout and error handling.
3. Document that FAISS/CodeBERT is deferred unless scope changes.
4. Run publish tests.

## Exact Relevant File Paths

- `services/publish-service/core/s3_uploader.py`
- `services/publish-service/tests`
- `docs/DECISIONS.md`
- `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`

## Functions and Modules Involved

- `_storefront_key()`
- `upload_bundle()`
- `verify_prefix_isolation()`
- `invalidate_cloudfront()`
- `wait_for_invalidation()`
- `publish_storefront()`

## Dependencies

- SAR-05

## Potential Failures to Check Before Starting

- Invalidation times out after upload
- Bucket policy broader than expected
- CloudFront URL host mismatch
- Scope documents still claim FAISS

## Integration Requirements

Feeds publication acceptance criteria and SID-11.

SAR-07 executes live/stubbed publish evidence.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-06` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06. Title: Repair-learning scope decision and S3/CloudFront safety verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/publish-service/core/s3_uploader.py, services/publish-service/tests, docs/DECISIONS.md, VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md.
Relevant functions/modules: _storefront_key(), upload_bundle(), verify_prefix_isolation(), invalidate_cloudfront(), wait_for_invalidation(), publish_storefront().

Implement the following:
1. Review prefix and version validation tests.
2. Verify invalidation poll timeout and error handling.
3. Document that FAISS/CodeBERT is deferred unless scope changes.
4. Run publish tests.

Expected behavior: Close the FAISS/CodeBERT decision and verify publish prefix/invalidation behavior without live AWS. Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Invalidation times out after upload
- Bucket policy broader than expected
- CloudFront URL host mismatch
- Scope documents still claim FAISS

Testing requirements:
- python -m pytest tests -q from services/publish-service
- Relevant root security/e2e tests

Acceptance criteria:
- Only storefront prefix is public
- Traversal version IDs are rejected
- Polling failure does not report a false live success

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-06` owned by Sarvesh.
Title: Repair-learning scope decision and S3/CloudFront safety verification (module M05/M06).

Inspect the implementation in these files:
- services/publish-service/core/s3_uploader.py
- services/publish-service/tests
- docs/DECISIONS.md
- VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/publish-service
- Relevant root security/e2e tests

Acceptance criteria to verify:
- Only storefront prefix is public
- Traversal version IDs are rejected
- Polling failure does not report a false live success

Failure modes to probe:
- Invalidation times out after upload
- Bucket policy broader than expected
- CloudFront URL host mismatch
- Scope documents still claim FAISS

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Learning-scope decision
- S3/CloudFront verification note
- Publish safety tests

## Acceptance Criteria

- Only storefront prefix is public
- Traversal version IDs are rejected
- Polling failure does not report a false live success

## Testing Requirements

- python -m pytest tests -q from services/publish-service
- Relevant root security/e2e tests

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
