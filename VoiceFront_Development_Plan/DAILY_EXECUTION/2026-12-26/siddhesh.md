# Daily Execution Sheet — Siddhesh

**Saturday, 26 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Architecture, Contracts, Security, Integration and Release Lead  
**Task:** `SID-03` — Resolve optional fields and strengthen contract tests  
**Priority / effort / status:** P1 / 6h / NOT STARTED

> Daily note: No holiday was confirmed; treat as a working day with a compressed integration window.

## Daily Objective

Prevent misleading request fields and ensure contract tests cover negative cases.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 26 December 2026 |
| Team member | Siddhesh |
| Technical track | Architecture, Contracts, Security, Integration and Release Lead |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SID-03` |
| Task title | Resolve optional fields and strengthen contract tests |
| Module | M01 Contracts |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Audit shop_id and optional request fields; document whether they are ignored, persisted or rejected; add focused tests for empty prompts, invalid versions and structured invalid_fields.

1. Trace shop_id from Flutter through ASR/NLP and confirm whether it has behavior.
2. Record the approved behavior in the contract and change log.
3. Add negative-path contract tests where coverage is missing.
4. Run root and relevant service suites.

## Exact Relevant File Paths

- `services/nlp-service/routers/extract.py`
- `services/asr-service/routers/transcribe.py`
- `tests/contract`
- `docs/procedure/api_contracts.md`
- `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md`

## Functions and Modules Involved

- `extract_nlp_metadata()`
- `transcribe_audio_endpoint()`
- `validate_storefront_spec()`

## Dependencies

- SID-02

## Potential Failures to Check Before Starting

- shop_id appears persisted but is ignored
- Tests depend on live Groq
- Contract docs drift from generated schemas

## Integration Requirements

Prevents client/backend assumptions from diverging.

Dhiren uses confirmed response shapes in DHI-02 and DHI-06.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SID-03` in repository `F:\VoiceFront-Store`.
Owner: Siddhesh. Module: M01 Contracts. Title: Resolve optional fields and strengthen contract tests.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/nlp-service/routers/extract.py, services/asr-service/routers/transcribe.py, tests/contract, docs/procedure/api_contracts.md, VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md.
Relevant functions/modules: extract_nlp_metadata(), transcribe_audio_endpoint(), validate_storefront_spec().

Implement the following:
1. Trace shop_id from Flutter through ASR/NLP and confirm whether it has behavior.
2. Record the approved behavior in the contract and change log.
3. Add negative-path contract tests where coverage is missing.
4. Run root and relevant service suites.

Expected behavior: Prevent misleading request fields and ensure contract tests cover negative cases. Audit shop_id and optional request fields; document whether they are ignored, persisted or rejected; add focused tests for empty prompts, invalid versions and structured invalid_fields.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- shop_id appears persisted but is ignored
- Tests depend on live Groq
- Contract docs drift from generated schemas

Testing requirements:
- python -m pytest tests/contract -q
- python -m pytest services/nlp-service/tests -q

Acceptance criteria:
- Unused fields are documented or fixed
- Negative-path tests pass
- No private API route or schema source-of-truth is changed

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SID-03` owned by Siddhesh.
Title: Resolve optional fields and strengthen contract tests (module M01 Contracts).

Inspect the implementation in these files:
- services/nlp-service/routers/extract.py
- services/asr-service/routers/transcribe.py
- tests/contract
- docs/procedure/api_contracts.md
- VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Audit shop_id and optional request fields; document whether they are ignored, persisted or rejected; add focused tests for empty prompts, invalid versions and structured invalid_fields.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests/contract -q
- python -m pytest services/nlp-service/tests -q

Acceptance criteria to verify:
- Unused fields are documented or fixed
- Negative-path tests pass
- No private API route or schema source-of-truth is changed

Failure modes to probe:
- shop_id appears persisted but is ignored
- Tests depend on live Groq
- Contract docs drift from generated schemas

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Documented optional-field behavior
- Additional contract tests
- Change-log entry

## Acceptance Criteria

- Unused fields are documented or fixed
- Negative-path tests pass
- No private API route or schema source-of-truth is changed

## Testing Requirements

- python -m pytest tests/contract -q
- python -m pytest services/nlp-service/tests -q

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
