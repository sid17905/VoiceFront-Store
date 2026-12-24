# Daily Execution Sheet — Siddhesh

**Friday, 25 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Architecture, Contracts, Security, Integration and Release Lead  
**Task:** `SID-02` — Audit shared contracts and standard error envelopes  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: First full implementation day.

## Daily Objective

Confirm that every service follows the shared schema, request headers and error shape before dependent work proceeds.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 25 December 2026 |
| Team member | Siddhesh |
| Technical track | Architecture, Contracts, Security, Integration and Release Lead |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SID-02` |
| Task title | Audit shared contracts and standard error envelopes |
| Module | M01 Contracts |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Compare all routers and schemas with INTEGRATION/API_CONTRACTS.md; inspect error handlers in common_utils/service_app.py; update contracts or code only for verified mismatches.

1. List each public route and compare its actual model with the contract.
2. Check success headers such as X-Request-ID and X-Storefront-Version.
3. Check 400/401/404/409/413/422/429/500/502/503 error formats.
4. Record mismatches and either fix them with tests or log a blocker.

## Exact Relevant File Paths

- `packages/schemas/entity_types.py`
- `packages/common_utils/service_app.py`
- `services/asr-service/routers/transcribe.py`
- `services/nlp-service/routers/extract.py`
- `services/layout-service/routers/generate.py`
- `services/qa-service/routers/qa.py`
- `services/publish-service/routers/publish.py`
- `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md`

## Functions and Modules Involved

- `create_app()`
- `VoiceStorefrontError`
- `NlpExtractResponse`
- `QaRunResponse`
- `PublishResponse`

## Dependencies

- SID-01

## Potential Failures to Check Before Starting

- Service implementations disagree with docs
- A contract change breaks the Flutter client
- Error payload shapes differ between handled and unhandled failures

## Integration Requirements

Freezes the interfaces used by Aayush, Dhiren and Sarvesh.

Dependencies hand off to SID-03, AAY-02 and DHI-02.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SID-02` in repository `F:\VoiceFront-Store`.
Owner: Siddhesh. Module: M01 Contracts. Title: Audit shared contracts and standard error envelopes.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: packages/schemas/entity_types.py, packages/common_utils/service_app.py, services/asr-service/routers/transcribe.py, services/nlp-service/routers/extract.py, services/layout-service/routers/generate.py, services/qa-service/routers/qa.py, services/publish-service/routers/publish.py, VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md.
Relevant functions/modules: create_app(), VoiceStorefrontError, NlpExtractResponse, QaRunResponse, PublishResponse.

Implement the following:
1. List each public route and compare its actual model with the contract.
2. Check success headers such as X-Request-ID and X-Storefront-Version.
3. Check 400/401/404/409/413/422/429/500/502/503 error formats.
4. Record mismatches and either fix them with tests or log a blocker.

Expected behavior: Confirm that every service follows the shared schema, request headers and error shape before dependent work proceeds. Compare all routers and schemas with INTEGRATION/API_CONTRACTS.md; inspect error handlers in common_utils/service_app.py; update contracts or code only for verified mismatches.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Service implementations disagree with docs
- A contract change breaks the Flutter client
- Error payload shapes differ between handled and unhandled failures

Testing requirements:
- python -m pytest tests/contract -q
- python -m pytest tests -q

Acceptance criteria:
- All five services are covered
- Every mismatch has a fix or blocker entry
- Fixed routes retain their invariant paths

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SID-02` owned by Siddhesh.
Title: Audit shared contracts and standard error envelopes (module M01 Contracts).

Inspect the implementation in these files:
- packages/schemas/entity_types.py
- packages/common_utils/service_app.py
- services/asr-service/routers/transcribe.py
- services/nlp-service/routers/extract.py
- services/layout-service/routers/generate.py
- services/qa-service/routers/qa.py
- services/publish-service/routers/publish.py
- VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Compare all routers and schemas with INTEGRATION/API_CONTRACTS.md; inspect error handlers in common_utils/service_app.py; update contracts or code only for verified mismatches.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests/contract -q
- python -m pytest tests -q

Acceptance criteria to verify:
- All five services are covered
- Every mismatch has a fix or blocker entry
- Fixed routes retain their invariant paths

Failure modes to probe:
- Service implementations disagree with docs
- A contract change breaks the Flutter client
- Error payload shapes differ between handled and unhandled failures

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Updated API_CONTRACTS.md
- Contract mismatch list
- Focused tests for any corrected contract

## Acceptance Criteria

- All five services are covered
- Every mismatch has a fix or blocker entry
- Fixed routes retain their invariant paths

## Testing Requirements

- python -m pytest tests/contract -q
- python -m pytest tests -q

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
