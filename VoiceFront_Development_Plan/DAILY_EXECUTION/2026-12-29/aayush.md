# Daily Execution Sheet — Aayush

**Tuesday, 29 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-05` — Multilingual normalization, simulator and explicit failure behavior  
**Priority / effort / status:** P1 / 6h / COMPLETED

> Daily note: Begin cross-module integration.

## Daily Objective

Complete only the multilingual ASR behavior that can be supported honestly by the current service and approved scope.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 29 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `AAY-05` |
| Task title | Multilingual normalization, simulator and explicit failure behavior |
| Module | M02 ASR |
| Priority | P1 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Implement or document Devanagari/currency normalization, keep IndicLID/IndicXlit as explicit limitations unless approved, verify simulator warnings and confirm upstream failures produce 503.

1. Review unused multilingual stubs and remove misleading claims from service behavior.
2. Implement small deterministic normalization improvements if tests justify them.
3. Verify simulator warning and mode field.
4. Run tests.

## Exact Relevant File Paths

- `services/asr-service/core/normalize.py`
- `services/asr-service/core/multilingual_asr.py`
- `services/asr-service/core/language_detect.py`
- `services/asr-service/core/whisper_engine.py`
- `services/asr-service/tests`

## Functions and Modules Involved

- `normalize_transcript()`
- `detect_language()`
- `transliterate_text()`
- `_simulator_response()`

## Dependencies

- AAY-02

## Potential Failures to Check Before Starting

- Stub module suggests IndicLID is implemented
- Normalization alters product names
- Language defaults hide user input
- Simulator mode enabled in deployment

## Integration Requirements

Coordinates with SID-09 voice integration.

AAY-07 benchmarks the finalized fallback/live behavior.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-05` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M02 ASR. Title: Multilingual normalization, simulator and explicit failure behavior.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/core/normalize.py, services/asr-service/core/multilingual_asr.py, services/asr-service/core/language_detect.py, services/asr-service/core/whisper_engine.py, services/asr-service/tests.
Relevant functions/modules: normalize_transcript(), detect_language(), transliterate_text(), _simulator_response().

Implement the following:
1. Review unused multilingual stubs and remove misleading claims from service behavior.
2. Implement small deterministic normalization improvements if tests justify them.
3. Verify simulator warning and mode field.
4. Run tests.

Expected behavior: Complete only the multilingual ASR behavior that can be supported honestly by the current service and approved scope. Implement or document Devanagari/currency normalization, keep IndicLID/IndicXlit as explicit limitations unless approved, verify simulator warnings and confirm upstream failures produce 503.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Stub module suggests IndicLID is implemented
- Normalization alters product names
- Language defaults hide user input
- Simulator mode enabled in deployment

Testing requirements:
- python -m pytest tests -q from services/asr-service

Acceptance criteria:
- Simulator cannot run accidentally in live mode
- Normalization does not invent facts
- Unsupported multilingual components are documented

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-05` owned by Aayush.
Title: Multilingual normalization, simulator and explicit failure behavior (module M02 ASR).

Inspect the implementation in these files:
- services/asr-service/core/normalize.py
- services/asr-service/core/multilingual_asr.py
- services/asr-service/core/language_detect.py
- services/asr-service/core/whisper_engine.py
- services/asr-service/tests

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Implement or document Devanagari/currency normalization, keep IndicLID/IndicXlit as explicit limitations unless approved, verify simulator warnings and confirm upstream failures produce 503.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/asr-service

Acceptance criteria to verify:
- Simulator cannot run accidentally in live mode
- Normalization does not invent facts
- Unsupported multilingual components are documented

Failure modes to probe:
- Stub module suggests IndicLID is implemented
- Normalization alters product names
- Language defaults hide user input
- Simulator mode enabled in deployment

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Deterministic normalization behavior
- Explicit limitation record
- ASR tests

## Acceptance Criteria

- Simulator cannot run accidentally in live mode
- Normalization does not invent facts
- Unsupported multilingual components are documented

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

- Completed tasks with task IDs and evidence: `AAY-05` — Confirmed deterministic Unicode digit/currency normalization without inventing facts; kept simulator explicit with warning/mode; mapped ASR upstream timeouts to 503; documented IndicLID/IndicXlit as deferred.
- Incomplete tasks with reason and remaining work: None in Aayush's deterministic scope; live-only checks remain blocked as noted below.
- Modified/added files: services/asr-service/core/normalize.py, services/asr-service/core/multilingual_asr.py, services/asr-service/core/language_detect.py, services/asr-service/core/whisper_engine.py, services/asr-service/routers/transcribe.py, services/asr-service/tests
- Tests executed and exact results: ASR suite -> 36 passed, 1 warning in 1.27s.
- Commit or change reference, if available: uncommitted working tree on branch `Aayush` (no commit or push requested).
- Actual failures encountered: No failure; timeout path now returns ASR_UPSTREAM_UNAVAILABLE with a timeout message and no fabricated transcript.
- New findings or decisions needed: Upstream call timeout is 25 s, server transcription timeout is 45 s; Flutter client timeout is 50 s (client exceeds server).
- Blockers and affected tasks/owners: B-005 for live audio and language-quality checks; deferred components remain explicitly out of scope.
- Carry-forward task IDs and proposed revised date: None for deterministic Aayush work; live-only evidence remains tracked under B-005/B-009 for 2027-01-06 release review.
- Next-day requirements and handoff notes: AAY-06 fallback multilingual extraction and fixture evaluation.
