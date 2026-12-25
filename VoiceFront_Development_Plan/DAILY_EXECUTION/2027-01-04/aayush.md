# Daily Execution Sheet — Aayush

**Monday, 4 January 2027**  
**Phase:** Phase 3 - Hardening and Integration Increment 2  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-10` — Voice/NLP latency and fallback path measurement  
**Priority / effort / status:** P1 / 6h / NOT STARTED

> Daily note: Saturday focused on browser E2E, security regression and latency.

## Daily Objective

Measure service latency for deterministic paths and document live-path prerequisites.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 4 January 2027 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `AAY-10` |
| Task title | Voice/NLP latency and fallback path measurement |
| Module | M09 Performance |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Time NLP fallback extraction, normalization and endpoint overhead; inspect timeout values for ASR and NLP; record results and any paths that cannot be measured without live credentials.

1. Run repeated offline extraction timings.
2. Record median and range with environment notes.
3. Review ASR/NLP timeouts against client timeouts.
4. Record live blockers and remaining measurement needs.

## Exact Relevant File Paths

- `services/asr-service/core/whisper_engine.py`
- `services/nlp-service/core/schema_builder.py`
- `docs/results.md`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `extract_storefront_spec()`
- `transcribe_audio()`
- `EXTRACTION_TIMEOUT_SECONDS`

## Dependencies

- AAY-08
- AAY-09

## Potential Failures to Check Before Starting

- Cold cache skews timing
- Windows filesystem overhead
- Live calls not measurable offline
- Client timeout shorter than server timeout

## Integration Requirements

Feeds SID-11 and the under-five-minute end-to-end assessment.

SID-10 includes timing evidence in release checks.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-10` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M09 Performance. Title: Voice/NLP latency and fallback path measurement.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/core/whisper_engine.py, services/nlp-service/core/schema_builder.py, docs/results.md, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: extract_storefront_spec(), transcribe_audio(), EXTRACTION_TIMEOUT_SECONDS.

Implement the following:
1. Run repeated offline extraction timings.
2. Record median and range with environment notes.
3. Review ASR/NLP timeouts against client timeouts.
4. Record live blockers and remaining measurement needs.

Expected behavior: Measure service latency for deterministic paths and document live-path prerequisites. Time NLP fallback extraction, normalization and endpoint overhead; inspect timeout values for ASR and NLP; record results and any paths that cannot be measured without live credentials.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Cold cache skews timing
- Windows filesystem overhead
- Live calls not measurable offline
- Client timeout shorter than server timeout

Testing requirements:
- Small deterministic timing script using existing public functions
- Existing NLP tests

Acceptance criteria:
- Measurements are reproducible and include mode
- Timeout mismatch is reported or fixed
- No single-run time is presented as a guarantee

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-10` owned by Aayush.
Title: Voice/NLP latency and fallback path measurement (module M09 Performance).

Inspect the implementation in these files:
- services/asr-service/core/whisper_engine.py
- services/nlp-service/core/schema_builder.py
- docs/results.md
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Time NLP fallback extraction, normalization and endpoint overhead; inspect timeout values for ASR and NLP; record results and any paths that cannot be measured without live credentials.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- Small deterministic timing script using existing public functions
- Existing NLP tests

Acceptance criteria to verify:
- Measurements are reproducible and include mode
- Timeout mismatch is reported or fixed
- No single-run time is presented as a guarantee

Failure modes to probe:
- Cold cache skews timing
- Windows filesystem overhead
- Live calls not measurable offline
- Client timeout shorter than server timeout

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Timing table
- Timeout consistency check
- Updated progress evidence

## Acceptance Criteria

- Measurements are reproducible and include mode
- Timeout mismatch is reported or fixed
- No single-run time is presented as a guarantee

## Testing Requirements

- Small deterministic timing script using existing public functions
- Existing NLP tests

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
