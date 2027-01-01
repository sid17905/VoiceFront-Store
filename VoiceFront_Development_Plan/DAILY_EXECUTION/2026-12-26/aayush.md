# Daily Execution Sheet — Aayush

**Saturday, 26 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-03` — Live extraction audit and structured invalid fields  
**Priority / effort / status:** P0 / 6h / COMPLETED

> Daily note: No holiday was confirmed; treat as a working day with a compressed integration window.

## Daily Objective

Verify live and fallback extraction behavior, retry logic and limited correction UX.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 26 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `AAY-03` |
| Task title | Live extraction audit and structured invalid fields |
| Module | M03 NLP |
| Priority | P0 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Inspect Groq extraction, JSON repair loop, fact-grounding checks and invalid_fields; exercise empty, long, malformed and unsupported prompts; fix verified issue handling without weakening tests.

1. Run NLP tests and gold-set test with output.
2. Inspect correction loop and fallback conditions.
3. Verify invalid_fields shape and reasons.
4. Fix defects or log blockers and rerun tests.

## Exact Relevant File Paths

- `services/nlp-service/core/schema_builder.py`
- `services/nlp-service/core/schema_validator.py`
- `services/nlp-service/routers/extract.py`
- `services/nlp-service/tests`

## Functions and Modules Involved

- `extract_storefront_spec()`
- `validate_storefront_spec()`
- `_check_model_facts()`
- `extract_nlp_metadata()`

## Dependencies

- SID-02
- SID-03

## Potential Failures to Check Before Starting

- Live key unavailable
- Model returns ungrounded facts
- Timeout triggers fallback silently
- Regex fallback misreads shop names

## Integration Requirements

Consumes confirmed API contract and feeds layout/client.

AAY-04 and AAY-06 extend tests and multilingual coverage.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-03` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M03 NLP. Title: Live extraction audit and structured invalid fields.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/nlp-service/core/schema_builder.py, services/nlp-service/core/schema_validator.py, services/nlp-service/routers/extract.py, services/nlp-service/tests.
Relevant functions/modules: extract_storefront_spec(), validate_storefront_spec(), _check_model_facts(), extract_nlp_metadata().

Implement the following:
1. Run NLP tests and gold-set test with output.
2. Inspect correction loop and fallback conditions.
3. Verify invalid_fields shape and reasons.
4. Fix defects or log blockers and rerun tests.

Expected behavior: Verify live and fallback extraction behavior, retry logic and limited correction UX. Inspect Groq extraction, JSON repair loop, fact-grounding checks and invalid_fields; exercise empty, long, malformed and unsupported prompts; fix verified issue handling without weakening tests.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Live key unavailable
- Model returns ungrounded facts
- Timeout triggers fallback silently
- Regex fallback misreads shop names

Testing requirements:
- python -m pytest tests -q from services/nlp-service

Acceptance criteria:
- All NLP tests pass
- Invalid fields have field and reason
- No direct Groq call exists outside the shared client
- No test threshold is weakened

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-03` owned by Aayush.
Title: Live extraction audit and structured invalid fields (module M03 NLP).

Inspect the implementation in these files:
- services/nlp-service/core/schema_builder.py
- services/nlp-service/core/schema_validator.py
- services/nlp-service/routers/extract.py
- services/nlp-service/tests

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect Groq extraction, JSON repair loop, fact-grounding checks and invalid_fields; exercise empty, long, malformed and unsupported prompts; fix verified issue handling without weakening tests.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/nlp-service

Acceptance criteria to verify:
- All NLP tests pass
- Invalid fields have field and reason
- No direct Groq call exists outside the shared client
- No test threshold is weakened

Failure modes to probe:
- Live key unavailable
- Model returns ungrounded facts
- Timeout triggers fallback silently
- Regex fallback misreads shop names

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Verified extraction flow
- Structured invalid-field evidence
- Updated NLP test results

## Acceptance Criteria

- All NLP tests pass
- Invalid fields have field and reason
- No direct Groq call exists outside the shared client
- No test threshold is weakened

## Testing Requirements

- python -m pytest tests -q from services/nlp-service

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

## End-of-Day Report

- Completed tasks with task IDs and evidence: `AAY-03` — Audited NLP extraction flow: structured invalid_fields as {field, reason}, shared Groq client only, schema validation, grounding checks and correction retry; explicit timeout fallback added.
- Incomplete tasks with reason and remaining work: None in Aayush's deterministic scope; live-only checks remain blocked as noted below.
- Modified/added files: services/nlp-service/core/schema_builder.py, services/nlp-service/core/schema_validator.py, services/nlp-service/routers/extract.py, services/nlp-service/tests
- Tests executed and exact results: python -m pytest tests -q from services/nlp-service -> 17 passed, 1 warning in 1.15s; gold extraction -> 7 passed, 1 warning in 1.06s; I-A5: PASS no direct Groq access (0 hits, allowed 0).
- Commit or change reference, if available: uncommitted working tree on branch `Aayush` (no commit or push requested).
- Actual failures encountered: No test failed; timeout now has a labelled fallback reason instead of silently breaking.
- New findings or decisions needed: The shared Groq client is the only Groq call path; malformed and ungrounded outputs are retried/flagged without weakening thresholds.
- Blockers and affected tasks/owners: B-005 prevents live Groq extraction comparison.
- Carry-forward task IDs and proposed revised date: None for deterministic Aayush work; live-only evidence remains tracked under B-005/B-017 for 2027-01-06 release review.
- Next-day requirements and handoff notes: AAY-04 edge-case tests and evaluation baseline.
