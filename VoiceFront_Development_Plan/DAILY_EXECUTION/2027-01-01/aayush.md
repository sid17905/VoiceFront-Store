# Daily Execution Sheet — Aayush

**Friday, 1 January 2027**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-08` — ASR error scenarios and NLP live/fallback measurement  
**Priority / effort / status:** P1 / 6h / COMPLETED

> Daily note: Harden security, infrastructure and documentation before the calendar boundary.

## Daily Objective

Confirm error handling and compare live versus fallback behavior when credentials are available.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 1 January 2027 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `AAY-08` |
| Task title | ASR error scenarios and NLP live/fallback measurement |
| Module | M02/M03 Verification |
| Priority | P1 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Exercise empty/corrupt audio, oversized payload, unsupported media, upstream timeout and simulator mode; compare extraction modes and record differences, falling back to deterministic verification when live is unavailable.

1. Run negative ASR cases.
2. Verify HTTP codes and error codes.
3. Run NLP tests in available mode.
4. Update blocker log for unavailable live measurements.

## Exact Relevant File Paths

- `services/asr-service/tests`
- `services/nlp-service/tests`
- `docs/results.md`
- `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`

## Functions and Modules Involved

- `validate_audio_content()`
- `transcribe_audio()`
- `extract_storefront_spec()`

## Dependencies

- AAY-05
- AAY-06

## Potential Failures to Check Before Starting

- Large request bypasses size cap
- Timeout maps to generic 502 incorrectly
- Groq unavailable in test process
- Fallback is mislabeled live

## Integration Requirements

Supplies failure-path evidence for SID-07 and SID-10.

AAY-09 validates voice integration in the client.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-08` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M02/M03 Verification. Title: ASR error scenarios and NLP live/fallback measurement.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/tests, services/nlp-service/tests, docs/results.md, VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md.
Relevant functions/modules: validate_audio_content(), transcribe_audio(), extract_storefront_spec().

Implement the following:
1. Run negative ASR cases.
2. Verify HTTP codes and error codes.
3. Run NLP tests in available mode.
4. Update blocker log for unavailable live measurements.

Expected behavior: Confirm error handling and compare live versus fallback behavior when credentials are available. Exercise empty/corrupt audio, oversized payload, unsupported media, upstream timeout and simulator mode; compare extraction modes and record differences, falling back to deterministic verification when live is unavailable.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Large request bypasses size cap
- Timeout maps to generic 502 incorrectly
- Groq unavailable in test process
- Fallback is mislabeled live

Testing requirements:
- ASR service pytest
- NLP service pytest
- Focused endpoint requests with invalid payloads

Acceptance criteria:
- Failures return honest error codes
- No stack trace or secret is exposed
- Mode is identified in measurements

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-08` owned by Aayush.
Title: ASR error scenarios and NLP live/fallback measurement (module M02/M03 Verification).

Inspect the implementation in these files:
- services/asr-service/tests
- services/nlp-service/tests
- docs/results.md
- VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Exercise empty/corrupt audio, oversized payload, unsupported media, upstream timeout and simulator mode; compare extraction modes and record differences, falling back to deterministic verification when live is unavailable.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- ASR service pytest
- NLP service pytest
- Focused endpoint requests with invalid payloads

Acceptance criteria to verify:
- Failures return honest error codes
- No stack trace or secret is exposed
- Mode is identified in measurements

Failure modes to probe:
- Large request bypasses size cap
- Timeout maps to generic 502 incorrectly
- Groq unavailable in test process
- Fallback is mislabeled live

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Error-scenario results
- Live/fallback comparison note
- Updated results section

## Acceptance Criteria

- Failures return honest error codes
- No stack trace or secret is exposed
- Mode is identified in measurements

## Testing Requirements

- ASR service pytest
- NLP service pytest
- Focused endpoint requests with invalid payloads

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

- Completed tasks with task IDs and evidence: `AAY-08` — Exercised empty/corrupt/unsupported/oversized/timeout/simulator ASR scenarios and NLP prompt/malformed/upstream/timeout paths; added regression tests for body-only oversize 413 and upstream timeout 503; documented unavailable live measurement.
- Incomplete tasks with reason and remaining work: None in Aayush's deterministic scope; live-only checks remain blocked as noted below.
- Modified/added files: services/asr-service/tests/test_asr_modes.py, services/asr-service/routers/transcribe.py, services/asr-service/core/whisper_engine.py, services/nlp-service/tests/integration/test_nlp_edge_cases.py, docs/results.md, VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md
- Tests executed and exact results: ASR suite -> 36 passed, 1 warning in 1.27s; NLP suite -> 17 passed, 1 warning in 1.15s; focused invalid-payload and timeout endpoint tests included.
- Commit or change reference, if available: uncommitted working tree on branch `Aayush` (no commit or push requested).
- Actual failures encountered: No unresolved failure; all failure paths return honest error codes without secrets or stack traces.
- New findings or decisions needed: ASR oversized body without Content-Length returns 413 ASR_FILE_TOO_LARGE; upstream timeout returns 503 ASR_UPSTREAM_UNAVAILABLE; simulator mode is explicit.
- Blockers and affected tasks/owners: B-005 for live Groq comparison.
- Carry-forward task IDs and proposed revised date: None for deterministic Aayush work; live-only evidence remains tracked under B-005/B-009 for 2027-01-06 release review.
- Next-day requirements and handoff notes: AAY-09 voice pipeline integration and transcript-to-spec verification.
