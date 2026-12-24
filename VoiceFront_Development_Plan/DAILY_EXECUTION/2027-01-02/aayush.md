# Daily Execution Sheet — Aayush

**Saturday, 2 January 2027**  
**Phase:** Phase 3 - Hardening and Integration Increment 2  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-09` — Voice pipeline integration support and transcript-to-spec verification  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: No holiday was confirmed; keep coordination light and prioritize verification.

## Daily Objective

Verify the ASR-to-NLP handoff used by the Flutter voice flow and resolve backend-side defects.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 2 January 2027 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `AAY-09` |
| Task title | Voice pipeline integration support and transcript-to-spec verification |
| Module | M09 Integration |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Coordinate with Siddhesh and Dhiren; validate transcript request/response and extraction payload; use a recorded sample when available and exercise failure responses without editing Flutter-owned files.

1. Validate multipart field names and locale values.
2. Confirm transcript text can be submitted as prompt.
3. Test live failure and fallback behavior.
4. Report client-side issues to Dhiren using a blocker entry.

## Exact Relevant File Paths

- `services/asr-service/routers/transcribe.py`
- `services/asr-service/core/whisper_engine.py`
- `services/nlp-service/routers/extract.py`
- `services/nlp-service/core/schema_builder.py`

## Functions and Modules Involved

- `transcribe_audio_endpoint()`
- `extract_nlp_metadata()`
- `VoiceFrontBackendService.transcribe() contract`

## Dependencies

- AAY-02
- AAY-05

## Potential Failures to Check Before Starting

- No Android device or Flutter runtime
- Sample WAV unavailable
- Locale string mismatch
- ASR succeeds but extraction falls back

## Integration Requirements

M3 voice checkpoint with Dhiren and Siddhesh.

AAY-10 measures final latency and fallback path.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-09` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M09 Integration. Title: Voice pipeline integration support and transcript-to-spec verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/routers/transcribe.py, services/asr-service/core/whisper_engine.py, services/nlp-service/routers/extract.py, services/nlp-service/core/schema_builder.py.
Relevant functions/modules: transcribe_audio_endpoint(), extract_nlp_metadata(), VoiceFrontBackendService.transcribe() contract.

Implement the following:
1. Validate multipart field names and locale values.
2. Confirm transcript text can be submitted as prompt.
3. Test live failure and fallback behavior.
4. Report client-side issues to Dhiren using a blocker entry.

Expected behavior: Verify the ASR-to-NLP handoff used by the Flutter voice flow and resolve backend-side defects. Coordinate with Siddhesh and Dhiren; validate transcript request/response and extraction payload; use a recorded sample when available and exercise failure responses without editing Flutter-owned files.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- No Android device or Flutter runtime
- Sample WAV unavailable
- Locale string mismatch
- ASR succeeds but extraction falls back

Testing requirements:
- ASR and NLP service pytest suites
- Endpoint handoff smoke test with fixture bytes

Acceptance criteria:
- Payloads match the client contract
- Backend errors are actionable
- Cross-owner issues are handed off, not silently edited

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-09` owned by Aayush.
Title: Voice pipeline integration support and transcript-to-spec verification (module M09 Integration).

Inspect the implementation in these files:
- services/asr-service/routers/transcribe.py
- services/asr-service/core/whisper_engine.py
- services/nlp-service/routers/extract.py
- services/nlp-service/core/schema_builder.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Coordinate with Siddhesh and Dhiren; validate transcript request/response and extraction payload; use a recorded sample when available and exercise failure responses without editing Flutter-owned files.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- ASR and NLP service pytest suites
- Endpoint handoff smoke test with fixture bytes

Acceptance criteria to verify:
- Payloads match the client contract
- Backend errors are actionable
- Cross-owner issues are handed off, not silently edited

Failure modes to probe:
- No Android device or Flutter runtime
- Sample WAV unavailable
- Locale string mismatch
- ASR succeeds but extraction falls back

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Voice handoff verification note
- Backend fixes or explicit blockers

## Acceptance Criteria

- Payloads match the client contract
- Backend errors are actionable
- Cross-owner issues are handed off, not silently edited

## Testing Requirements

- ASR and NLP service pytest suites
- Endpoint handoff smoke test with fixture bytes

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
