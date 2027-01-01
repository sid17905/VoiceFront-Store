# Daily Execution Sheet — Aayush

**Friday, 25 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-02` — Align language selection, detected-language reporting and normalization  
**Priority / effort / status:** P0 / 6h / COMPLETED

> Daily note: First full implementation day.

## Daily Objective

Make the ASR request/response language behavior consistent with the Flutter client and approved locale scope.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 25 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `AAY-02` |
| Task title | Align language selection, detected-language reporting and normalization |
| Module | M02 ASR |
| Priority | P0 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Review optional language input, Whisper detected language mapping and transcript normalization; add focused tests for English/Hindi/Marathi language tags and numeric/currency normalization.

1. Trace Flutter language field into ASR.
2. Verify detected-language fallback and language-name mapping.
3. Test Devanagari digit and currency normalization.
4. Run service tests and record scope limitations.

## Exact Relevant File Paths

- `services/asr-service/routers/transcribe.py`
- `services/asr-service/core/whisper_engine.py`
- `services/asr-service/core/normalize.py`
- `services/asr-service/tests`

## Functions and Modules Involved

- `_live_call()`
- `normalize_transcript()`
- `TranscriptionResponse`
- `detect_language()`

## Dependencies

- SID-02
- AAY-01

## Potential Failures to Check Before Starting

- Requested language overrides evidence incorrectly
- Whisper omits language
- Normalization changes shop facts
- Hindi/Marathi audio cannot be verified without samples

## Integration Requirements

Required by Dhiren's client voice flow and Siddhesh's API contract.

AAY-05 builds multilingual behavior on this contract.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-02` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M02 ASR. Title: Align language selection, detected-language reporting and normalization.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/routers/transcribe.py, services/asr-service/core/whisper_engine.py, services/asr-service/core/normalize.py, services/asr-service/tests.
Relevant functions/modules: _live_call(), normalize_transcript(), TranscriptionResponse, detect_language().

Implement the following:
1. Trace Flutter language field into ASR.
2. Verify detected-language fallback and language-name mapping.
3. Test Devanagari digit and currency normalization.
4. Run service tests and record scope limitations.

Expected behavior: Make the ASR request/response language behavior consistent with the Flutter client and approved locale scope. Review optional language input, Whisper detected language mapping and transcript normalization; add focused tests for English/Hindi/Marathi language tags and numeric/currency normalization.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Requested language overrides evidence incorrectly
- Whisper omits language
- Normalization changes shop facts
- Hindi/Marathi audio cannot be verified without samples

Testing requirements:
- python -m pytest tests -q from services/asr-service

Acceptance criteria:
- Client/accepted language values are handled consistently
- Detected language is returned honestly
- Normalization tests cover currency and Unicode digits

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-02` owned by Aayush.
Title: Align language selection, detected-language reporting and normalization (module M02 ASR).

Inspect the implementation in these files:
- services/asr-service/routers/transcribe.py
- services/asr-service/core/whisper_engine.py
- services/asr-service/core/normalize.py
- services/asr-service/tests

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Review optional language input, Whisper detected language mapping and transcript normalization; add focused tests for English/Hindi/Marathi language tags and numeric/currency normalization.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/asr-service

Acceptance criteria to verify:
- Client/accepted language values are handled consistently
- Detected language is returned honestly
- Normalization tests cover currency and Unicode digits

Failure modes to probe:
- Requested language overrides evidence incorrectly
- Whisper omits language
- Normalization changes shop facts
- Hindi/Marathi audio cannot be verified without samples

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Aligned language handling
- Focused ASR tests
- Documented multilingual limitations

## Acceptance Criteria

- Client/accepted language values are handled consistently
- Detected language is returned honestly
- Normalization tests cover currency and Unicode digits

## Testing Requirements

- python -m pytest tests -q from services/asr-service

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

- Completed tasks with task IDs and evidence: `AAY-02` — Language hint normalization, detected-language reporting, and Unicode digit/currency transcript normalization verified with focused tests.
- Incomplete tasks with reason and remaining work: None in Aayush's deterministic scope; live-only checks remain blocked as noted below.
- Modified/added files: services/asr-service/routers/transcribe.py, services/asr-service/core/whisper_engine.py, services/asr-service/core/normalize.py, services/asr-service/tests
- Tests executed and exact results: python -m pytest tests -q from services/asr-service -> 36 passed, 1 warning in 1.27s.
- Commit or change reference, if available: uncommitted working tree on branch `Aayush` (no commit or push requested).
- Actual failures encountered: No failure; normalization preserves non-currency words and shop facts.
- New findings or decisions needed: Supported hints remain en/hi/mr; unknown detected languages are reported honestly rather than replaced by the request hint.
- Blockers and affected tasks/owners: B-005 for live Hindi/Marathi audio quality measurement.
- Carry-forward task IDs and proposed revised date: None for deterministic Aayush work; live-only evidence remains tracked under B-005/B-009 for 2027-01-06 release review.
- Next-day requirements and handoff notes: AAY-03 NLP live/fallback audit and structured invalid fields.
