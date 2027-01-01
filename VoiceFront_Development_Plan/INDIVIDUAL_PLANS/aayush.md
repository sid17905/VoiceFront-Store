# Aayush — Individual Development Plan

## Role

**Technical track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Primary modules:** M02, M03

## Ownership Rules

- The task IDs below are the only scheduled tasks for this person and match `MASTER_DAY_BY_DAY_PLAN.md`.
- Do not modify another owner's files without an explicit integration handoff from Siddhesh.
- Preserve task IDs during carry-forward and report all failures and findings daily.
- No task is complete without command/test evidence or an explicit manual-verification note.

## Schedule Overview

| Date | Task ID | Task | Priority | Effort | Status |
|---|---|---|---|---|---|
| Thursday, 24 December 2026 | `AAY-01` | ASR baseline, validation checks and mode audit | P0 | 2h | COMPLETED |
| Friday, 25 December 2026 | `AAY-02` | Align language selection, detected-language reporting and normalization | P0 | 6h | COMPLETED |
| Saturday, 26 December 2026 | `AAY-03` | Live extraction audit and structured invalid fields | P0 | 6h | COMPLETED |
| Monday, 28 December 2026 | `AAY-04` | NLP edge-case tests and evaluation dataset baseline | P1 | 6h | COMPLETED |
| Tuesday, 29 December 2026 | `AAY-05` | Multilingual normalization, simulator and explicit failure behavior | P1 | 6h | COMPLETED |
| Wednesday, 30 December 2026 | `AAY-06` | Fallback multilingual extraction and fixture evaluation | P0 | 6h | COMPLETED |
| Thursday, 31 December 2026 | `AAY-07` | Audio/text benchmark harness and honest measurement | P0 | 7h | COMPLETED |
| Friday, 1 January 2027 | `AAY-08` | ASR error scenarios and NLP live/fallback measurement | P1 | 6h | COMPLETED |
| Saturday, 2 January 2027 | `AAY-09` | Voice pipeline integration support and transcript-to-spec verification | P0 | 6h | COMPLETED |
| Monday, 4 January 2027 | `AAY-10` | Voice/NLP latency and fallback path measurement | P1 | 6h | COMPLETED |
| Tuesday, 5 January 2027 | `AAY-11` | Resolve carried ASR/NLP defects and update service notes | P0 | 7h | COMPLETED |
| Wednesday, 6 January 2027 | `AAY-12` | Final ASR/NLP regression and voice rehearsal support | P0 | 6h | COMPLETED |

## Operating Instructions

1. Before development, review this day's sheet, dependencies and previous-day report.
2. Use the DeepSeek prompt to implement only the day's assigned task.
3. Use the Astra prompt to inspect, test and challenge the implementation.
4. Record actual failures, findings, test output and handoff notes before closing the day.
5. Carry unfinished work forward under the same task ID; never silently remove or downgrade it.

---

## Thursday, 24 December 2026 — `AAY-01`

### Daily Objective

Verify the current ASR service baseline and record voice-path limitations without changing behavior.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 24 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 0 - Mobilization and Baseline |
| Task ID | `AAY-01` |
| Task title | ASR baseline, validation checks and mode audit |
| Module | M02 ASR |
| Priority | P0 |
| Estimated effort | 2h |
| Status | COMPLETED |

## Detailed Implementation Steps

Inspect ASR routes, whisper engine and validation; run service tests; confirm live mode fails closed and simulator mode requires explicit configuration; record unavailable tooling.

1. Run ASR tests.
2. Inspect live/simulator mode branching and error mappings.
3. Check accepted formats, magic bytes and 25 MB cap.
4. Record baseline evidence and blockers.

## Exact Relevant File Paths

- `services/asr-service/main.py`
- `services/asr-service/routers/transcribe.py`
- `services/asr-service/core/whisper_engine.py`
- `services/asr-service/core/validation.py`
- `services/asr-service/tests`

## Functions and Modules Involved

- `transcribe_audio_endpoint()`
- `transcribe_audio()`
- `validate_audio_upload()`
- `validate_audio_content()`

## Dependencies

- SID-01

## Potential Failures to Check Before Starting

- Missing Groq key makes live mode return 503
- No real audio fixture exists
- MIME/extension validation differs across clients
- ASR tooling unavailable

## Integration Requirements

Provides baseline to voice integration work.

AAY-02 uses confirmed mode behavior.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-01` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M02 ASR. Title: ASR baseline, validation checks and mode audit.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/main.py, services/asr-service/routers/transcribe.py, services/asr-service/core/whisper_engine.py, services/asr-service/core/validation.py, services/asr-service/tests.
Relevant functions/modules: transcribe_audio_endpoint(), transcribe_audio(), validate_audio_upload(), validate_audio_content().

Implement the following:
1. Run ASR tests.
2. Inspect live/simulator mode branching and error mappings.
3. Check accepted formats, magic bytes and 25 MB cap.
4. Record baseline evidence and blockers.

Expected behavior: Verify the current ASR service baseline and record voice-path limitations without changing behavior. Inspect ASR routes, whisper engine and validation; run service tests; confirm live mode fails closed and simulator mode requires explicit configuration; record unavailable tooling.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Missing Groq key makes live mode return 503
- No real audio fixture exists
- MIME/extension validation differs across clients
- ASR tooling unavailable

Testing requirements:
- python -m pytest tests -q from services/asr-service

Acceptance criteria:
- All existing ASR tests pass or failures are logged
- Mode behavior is documented
- No simulator transcript is accepted as live evidence

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-01` owned by Aayush.
Title: ASR baseline, validation checks and mode audit (module M02 ASR).

Inspect the implementation in these files:
- services/asr-service/main.py
- services/asr-service/routers/transcribe.py
- services/asr-service/core/whisper_engine.py
- services/asr-service/core/validation.py
- services/asr-service/tests

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect ASR routes, whisper engine and validation; run service tests; confirm live mode fails closed and simulator mode requires explicit configuration; record unavailable tooling.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/asr-service

Acceptance criteria to verify:
- All existing ASR tests pass or failures are logged
- Mode behavior is documented
- No simulator transcript is accepted as live evidence

Failure modes to probe:
- Missing Groq key makes live mode return 503
- No real audio fixture exists
- MIME/extension validation differs across clients
- ASR tooling unavailable

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- ASR baseline note
- List of verified limitations
- Initial blocker entries

## Acceptance Criteria

- All existing ASR tests pass or failures are logged
- Mode behavior is documented
- No simulator transcript is accepted as live evidence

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

---

## Friday, 25 December 2026 — `AAY-02`

### Daily Objective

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

---

## Saturday, 26 December 2026 — `AAY-03`

### Daily Objective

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

---

## Monday, 28 December 2026 — `AAY-04`

### Daily Objective

Make extraction behavior measurable and protect failure paths before integration.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 28 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `AAY-04` |
| Task title | NLP edge-case tests and evaluation dataset baseline |
| Module | M03 NLP |
| Priority | P1 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Add tests for prompt boundaries, malformed model output, upstream exception, correction retry and no-marker shop names; validate multilingual fixture loading and evaluation script dependencies.

1. Identify untested failure paths.
2. Add or refine tests without weakening existing assertions.
3. Run evaluator in available mode and record its result.
4. Record any missing live credentials or clips.

## Exact Relevant File Paths

- `services/nlp-service/tests`
- `scripts/evaluate_multilingual.py`
- `data/seed/storefront_specs/gold/prompts.json`
- `data/seed/storefront_specs/multilingual.json`

## Functions and Modules Involved

- `test_gold_set_extraction()`
- `measure_text()`
- `score()`

## Dependencies

- AAY-03

## Potential Failures to Check Before Starting

- Tests accidentally call Groq
- Fixtures are edited instead of supplemented
- Evaluator depends on missing packages
- Sample size is presented as general accuracy

## Integration Requirements

Provides measurement baseline for SID-11 and AAY-07.

AAY-06 uses fixtures for multilingual fallback checks.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-04` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M03 NLP. Title: NLP edge-case tests and evaluation dataset baseline.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/nlp-service/tests, scripts/evaluate_multilingual.py, data/seed/storefront_specs/gold/prompts.json, data/seed/storefront_specs/multilingual.json.
Relevant functions/modules: test_gold_set_extraction(), measure_text(), score().

Implement the following:
1. Identify untested failure paths.
2. Add or refine tests without weakening existing assertions.
3. Run evaluator in available mode and record its result.
4. Record any missing live credentials or clips.

Expected behavior: Make extraction behavior measurable and protect failure paths before integration. Add tests for prompt boundaries, malformed model output, upstream exception, correction retry and no-marker shop names; validate multilingual fixture loading and evaluation script dependencies.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Tests accidentally call Groq
- Fixtures are edited instead of supplemented
- Evaluator depends on missing packages
- Sample size is presented as general accuracy

Testing requirements:
- python -m pytest tests -q from services/nlp-service
- python scripts/evaluate_multilingual.py --help or documented offline run

Acceptance criteria:
- Tests cover at least one upstream failure and one malformed-output path
- Existing tests remain intact
- Evaluation results identify mode and input set

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-04` owned by Aayush.
Title: NLP edge-case tests and evaluation dataset baseline (module M03 NLP).

Inspect the implementation in these files:
- services/nlp-service/tests
- scripts/evaluate_multilingual.py
- data/seed/storefront_specs/gold/prompts.json
- data/seed/storefront_specs/multilingual.json

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Add tests for prompt boundaries, malformed model output, upstream exception, correction retry and no-marker shop names; validate multilingual fixture loading and evaluation script dependencies.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/nlp-service
- python scripts/evaluate_multilingual.py --help or documented offline run

Acceptance criteria to verify:
- Tests cover at least one upstream failure and one malformed-output path
- Existing tests remain intact
- Evaluation results identify mode and input set

Failure modes to probe:
- Tests accidentally call Groq
- Fixtures are edited instead of supplemented
- Evaluator depends on missing packages
- Sample size is presented as general accuracy

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- New NLP edge-case tests
- Baseline evaluation evidence
- Dataset limitations note

## Acceptance Criteria

- Tests cover at least one upstream failure and one malformed-output path
- Existing tests remain intact
- Evaluation results identify mode and input set

## Testing Requirements

- python -m pytest tests -q from services/nlp-service
- python scripts/evaluate_multilingual.py --help or documented offline run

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

---

## Tuesday, 29 December 2026 — `AAY-05`

### Daily Objective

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

---

## Wednesday, 30 December 2026 — `AAY-06`

### Daily Objective

Verify fallback extraction for English, Hindi and Marathi text briefs and correct clear defects.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 30 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `AAY-06` |
| Task title | Fallback multilingual extraction and fixture evaluation |
| Module | M03 NLP |
| Priority | P0 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Run multilingual fixture cases through extraction; inspect category, shop, one product, price, city, hours and contact; fix deterministic parsing gaps without changing the shared schema.

1. Run offline multilingual evaluation and capture per-case results.
2. Identify repeated failures by locale.
3. Fix fallback logic with tests.
4. Rerun gold and multilingual checks.

## Exact Relevant File Paths

- `services/nlp-service/core/schema_builder.py`
- `data/seed/storefront_specs/multilingual.json`
- `scripts/evaluate_multilingual.py`
- `services/nlp-service/tests`

## Functions and Modules Involved

- `_shop_name()`
- `_heuristic_fallback_extractor()`
- `extract_storefront_spec()`
- `measure_text()`

## Dependencies

- AAY-03
- AAY-04

## Potential Failures to Check Before Starting

- Devanagari punctuation confuses parsing
- Category keyword miss
- Contact extraction crosses fields
- Changing regex breaks English gold set

## Integration Requirements

Feeds Dhiren's localized draft editing and layout.

AAY-08 measures final NLP behavior.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-06` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M03 NLP. Title: Fallback multilingual extraction and fixture evaluation.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/nlp-service/core/schema_builder.py, data/seed/storefront_specs/multilingual.json, scripts/evaluate_multilingual.py, services/nlp-service/tests.
Relevant functions/modules: _shop_name(), _heuristic_fallback_extractor(), extract_storefront_spec(), measure_text().

Implement the following:
1. Run offline multilingual evaluation and capture per-case results.
2. Identify repeated failures by locale.
3. Fix fallback logic with tests.
4. Rerun gold and multilingual checks.

Expected behavior: Verify fallback extraction for English, Hindi and Marathi text briefs and correct clear defects. Run multilingual fixture cases through extraction; inspect category, shop, one product, price, city, hours and contact; fix deterministic parsing gaps without changing the shared schema.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Devanagari punctuation confuses parsing
- Category keyword miss
- Contact extraction crosses fields
- Changing regex breaks English gold set

Testing requirements:
- python -m pytest tests -q from services/nlp-service
- Offline multilingual evaluator run

Acceptance criteria:
- Gold-set thresholds still pass
- Confirmed multilingual parsing defects are fixed
- Results distinguish fallback from live mode

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-06` owned by Aayush.
Title: Fallback multilingual extraction and fixture evaluation (module M03 NLP).

Inspect the implementation in these files:
- services/nlp-service/core/schema_builder.py
- data/seed/storefront_specs/multilingual.json
- scripts/evaluate_multilingual.py
- services/nlp-service/tests

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run multilingual fixture cases through extraction; inspect category, shop, one product, price, city, hours and contact; fix deterministic parsing gaps without changing the shared schema.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/nlp-service
- Offline multilingual evaluator run

Acceptance criteria to verify:
- Gold-set thresholds still pass
- Confirmed multilingual parsing defects are fixed
- Results distinguish fallback from live mode

Failure modes to probe:
- Devanagari punctuation confuses parsing
- Category keyword miss
- Contact extraction crosses fields
- Changing regex breaks English gold set

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Updated fallback extraction if required
- Per-locale evaluation table
- NLP regression tests

## Acceptance Criteria

- Gold-set thresholds still pass
- Confirmed multilingual parsing defects are fixed
- Results distinguish fallback from live mode

## Testing Requirements

- python -m pytest tests -q from services/nlp-service
- Offline multilingual evaluator run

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

---

## Thursday, 31 December 2026 — `AAY-07`

### Daily Objective

Run the available evaluation harnesses and record measured voice/extraction results without inventing WER.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 31 December 2026 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `AAY-07` |
| Task title | Audio/text benchmark harness and honest measurement |
| Module | M02/M03 Evaluation |
| Priority | P0 |
| Estimated effort | 7h |
| Status | COMPLETED |

## Detailed Implementation Steps

Execute fallback/gold and multilingual text evaluation; inspect the audio manifest workflow; if licensed clips and Groq access are absent, record a blocker and run only deterministic checks.

1. Run gold-set and multilingual text evaluations.
2. Check audio manifest and WER test prerequisites.
3. Record sample counts, modes and failures.
4. Send measured values to Siddhesh for release evidence.

## Exact Relevant File Paths

- `scripts/evaluate_multilingual.py`
- `services/asr-service/tests/integration/test_wer.py`
- `services/nlp-service/tests/integration/test_schema_f1.py`
- `docs/results.md`

## Functions and Modules Involved

- `measure_text()`
- `measure_audio()`
- `test_wer workflow`

## Dependencies

- AAY-05
- AAY-06

## Potential Failures to Check Before Starting

- No licensed audio files
- Groq quota or key unavailable
- Package missing for evaluator
- Small sample misinterpreted

## Integration Requirements

Feeds M2 measurement checkpoint and final docs.

SID-11 uses the output for release candidate metrics.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-07` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M02/M03 Evaluation. Title: Audio/text benchmark harness and honest measurement.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: scripts/evaluate_multilingual.py, services/asr-service/tests/integration/test_wer.py, services/nlp-service/tests/integration/test_schema_f1.py, docs/results.md.
Relevant functions/modules: measure_text(), measure_audio(), test_wer workflow.

Implement the following:
1. Run gold-set and multilingual text evaluations.
2. Check audio manifest and WER test prerequisites.
3. Record sample counts, modes and failures.
4. Send measured values to Siddhesh for release evidence.

Expected behavior: Run the available evaluation harnesses and record measured voice/extraction results without inventing WER. Execute fallback/gold and multilingual text evaluation; inspect the audio manifest workflow; if licensed clips and Groq access are absent, record a blocker and run only deterministic checks.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- No licensed audio files
- Groq quota or key unavailable
- Package missing for evaluator
- Small sample misinterpreted

Testing requirements:
- NLP gold-set pytest
- Multilingual evaluator offline run
- ASR integration test when clips and key exist

Acceptance criteria:
- Every reported value names mode, input set and environment
- Missing audio data is logged, not replaced with a target
- No synthetic transcript is presented as WER evidence

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-07` owned by Aayush.
Title: Audio/text benchmark harness and honest measurement (module M02/M03 Evaluation).

Inspect the implementation in these files:
- scripts/evaluate_multilingual.py
- services/asr-service/tests/integration/test_wer.py
- services/nlp-service/tests/integration/test_schema_f1.py
- docs/results.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Execute fallback/gold and multilingual text evaluation; inspect the audio manifest workflow; if licensed clips and Groq access are absent, record a blocker and run only deterministic checks.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- NLP gold-set pytest
- Multilingual evaluator offline run
- ASR integration test when clips and key exist

Acceptance criteria to verify:
- Every reported value names mode, input set and environment
- Missing audio data is logged, not replaced with a target
- No synthetic transcript is presented as WER evidence

Failure modes to probe:
- No licensed audio files
- Groq quota or key unavailable
- Package missing for evaluator
- Small sample misinterpreted

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Evaluation output
- WER blocker or measured result
- Latency and quality observations

## Acceptance Criteria

- Every reported value names mode, input set and environment
- Missing audio data is logged, not replaced with a target
- No synthetic transcript is presented as WER evidence

## Testing Requirements

- NLP gold-set pytest
- Multilingual evaluator offline run
- ASR integration test when clips and key exist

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

---

## Friday, 1 January 2027 — `AAY-08`

### Daily Objective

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

---

## Saturday, 2 January 2027 — `AAY-09`

### Daily Objective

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
| Status | COMPLETED |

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

---

## Monday, 4 January 2027 — `AAY-10`

### Daily Objective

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
| Status | COMPLETED |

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

---

## Tuesday, 5 January 2027 — `AAY-11`

### Daily Objective

Close carried voice/extraction defects and provide accurate module notes for release.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 5 January 2027 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 4 - Release Candidate and Staging |
| Task ID | `AAY-11` |
| Task title | Resolve carried ASR/NLP defects and update service notes |
| Module | M02/M03 Release Candidate |
| Priority | P0 |
| Estimated effort | 7h |
| Status | COMPLETED |

## Detailed Implementation Steps

Address only prioritized defects from AAY-08 to AAY-10; rerun ASR/NLP tests and multilingual/gold evaluations; summarize supported languages, fallback rules and limitations.

1. Review carry-forward list.
2. Fix prioritized defects with focused tests.
3. Rerun all ASR/NLP checks.
4. Update documentation and report evidence.

## Exact Relevant File Paths

- `services/asr-service`
- `services/nlp-service`
- `docs/results.md`
- `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`

## Functions and Modules Involved

- `ASR request flow`
- `NLP extraction and validation flow`

## Dependencies

- AAY-08
- AAY-09
- AAY-10

## Potential Failures to Check Before Starting

- Carry-forward exceeds available effort
- Multilingual live data still absent
- Fix causes fallback regression

## Integration Requirements

Release-candidate input for SID-11 and SAR-11.

AAY-12 performs final regression and rehearsal support.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-11` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M02/M03 Release Candidate. Title: Resolve carried ASR/NLP defects and update service notes.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service, services/nlp-service, docs/results.md, VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md.
Relevant functions/modules: ASR request flow, NLP extraction and validation flow.

Implement the following:
1. Review carry-forward list.
2. Fix prioritized defects with focused tests.
3. Rerun all ASR/NLP checks.
4. Update documentation and report evidence.

Expected behavior: Close carried voice/extraction defects and provide accurate module notes for release. Address only prioritized defects from AAY-08 to AAY-10; rerun ASR/NLP tests and multilingual/gold evaluations; summarize supported languages, fallback rules and limitations.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Carry-forward exceeds available effort
- Multilingual live data still absent
- Fix causes fallback regression

Testing requirements:
- python -m pytest tests -q from services/asr-service
- python -m pytest tests -q from services/nlp-service

Acceptance criteria:
- No known P0 defect remains without a blocker
- All service tests pass
- Documentation matches measured behavior

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-11` owned by Aayush.
Title: Resolve carried ASR/NLP defects and update service notes (module M02/M03 Release Candidate).

Inspect the implementation in these files:
- services/asr-service
- services/nlp-service
- docs/results.md
- VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Address only prioritized defects from AAY-08 to AAY-10; rerun ASR/NLP tests and multilingual/gold evaluations; summarize supported languages, fallback rules and limitations.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/asr-service
- python -m pytest tests -q from services/nlp-service

Acceptance criteria to verify:
- No known P0 defect remains without a blocker
- All service tests pass
- Documentation matches measured behavior

Failure modes to probe:
- Carry-forward exceeds available effort
- Multilingual live data still absent
- Fix causes fallback regression

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Resolved defects
- Final ASR/NLP evidence
- Updated limitations

## Acceptance Criteria

- No known P0 defect remains without a blocker
- All service tests pass
- Documentation matches measured behavior

## Testing Requirements

- python -m pytest tests -q from services/asr-service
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

---

## Wednesday, 6 January 2027 — `AAY-12`

### Daily Objective

Provide final voice/extraction evidence and support the integrated rehearsal.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 6 January 2027 |
| Team member | Aayush |
| Technical track | Voice Input, ASR and NLP/Multilingual Extraction Engineer |
| Project phase | Phase 5 - Final Verification and Handover |
| Task ID | `AAY-12` |
| Task title | Final ASR/NLP regression and voice rehearsal support |
| Module | M11 Release |
| Priority | P0 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Run ASR/NLP suites and available evaluations, verify no test is skipped without reason, participate in the voice rehearsal and report exact results to Siddhesh.

1. Run final ASR/NLP suites.
2. Run available evaluations and record mode/sample size.
3. Support live rehearsal and fallback path.
4. Update tracker and report blockers.

## Exact Relevant File Paths

- `services/asr-service/tests`
- `services/nlp-service/tests`
- `docs/results.md`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Final ASR/NLP regression`
- `Rehearsal voice path`

## Dependencies

- AAY-11
- SID-11
- DHI-11

## Potential Failures to Check Before Starting

- Final environment lacks keys or audio
- Rehearsal path fails after prior pass
- Regression appears late

## Integration Requirements

M5 final release evidence.

Siddhesh records the final sign-off decision.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `AAY-12` in repository `F:\VoiceFront-Store`.
Owner: Aayush. Module: M11 Release. Title: Final ASR/NLP regression and voice rehearsal support.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/asr-service/tests, services/nlp-service/tests, docs/results.md, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Final ASR/NLP regression, Rehearsal voice path.

Implement the following:
1. Run final ASR/NLP suites.
2. Run available evaluations and record mode/sample size.
3. Support live rehearsal and fallback path.
4. Update tracker and report blockers.

Expected behavior: Provide final voice/extraction evidence and support the integrated rehearsal. Run ASR/NLP suites and available evaluations, verify no test is skipped without reason, participate in the voice rehearsal and report exact results to Siddhesh.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Final environment lacks keys or audio
- Rehearsal path fails after prior pass
- Regression appears late

Testing requirements:
- ASR service pytest
- NLP service pytest
- Available multilingual/gold evaluation

Acceptance criteria:
- Results are measured and recorded
- Skipped or unavailable checks are explicit
- No unverified live claim is made

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `AAY-12` owned by Aayush.
Title: Final ASR/NLP regression and voice rehearsal support (module M11 Release).

Inspect the implementation in these files:
- services/asr-service/tests
- services/nlp-service/tests
- docs/results.md
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run ASR/NLP suites and available evaluations, verify no test is skipped without reason, participate in the voice rehearsal and report exact results to Siddhesh.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- ASR service pytest
- NLP service pytest
- Available multilingual/gold evaluation

Acceptance criteria to verify:
- Results are measured and recorded
- Skipped or unavailable checks are explicit
- No unverified live claim is made

Failure modes to probe:
- Final environment lacks keys or audio
- Rehearsal path fails after prior pass
- Regression appears late

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final voice/extraction evidence
- Rehearsal notes

## Acceptance Criteria

- Results are measured and recorded
- Skipped or unavailable checks are explicit
- No unverified live claim is made

## Testing Requirements

- ASR service pytest
- NLP service pytest
- Available multilingual/gold evaluation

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


## Completion Evidence (through 2027-01-06)

All Aayush-owned tasks `AAY-01` through `AAY-12` are completed on branch `Aayush` with the evidence below; no other owner's tasks or files were changed.

- `AAY-01` / `AAY-02`: ASR baseline, mode audit, language normalization and detected-language reporting verified; ASR suite 36 passed, 1 warning in 1.27s.
- `AAY-03`: Structured invalid fields, shared Groq client audit, grounding and correction retry verified; NLP suite 17 passed, 1 warning in 1.15s; I-A5 PASS (PASS no direct Groq access (0 hits, allowed 0)).
- `AAY-04`: NLP edge-case tests and offline evaluator prerequisites verified; development 30/30, holdout 15/15 usable in fallback.
- `AAY-05`: Devanagari/currency normalization, explicit simulator warning/mode and fail-closed ASR errors verified; ASR suite 36 passed, 1 warning in 1.27s; IndicLID/IndicXlit remain deferred.
- `AAY-06`: Hindi/Marathi tailoring-service category defect fixed; all 45/45 multilingual fixtures usable in fallback; gold thresholds pass.
- `AAY-07`: Offline benchmark script and honest measurements recorded; audio/WER status BLOCKED by B-005; no WER fabricated.
- `AAY-08`: ASR empty/corrupt/unsupported/oversized/upstream-timeout/simulator scenarios and NLP error/timeout scenarios verified; live comparison blocked by B-005.
- `AAY-09`: Voice pipeline contract tests pass (9 passed, 1 warning in 2.02s); multipart `audio_file`/`language` normalization, simulator transcript to NLP `transcript` fallback, and live 503 no-fabrication path verified.
- `AAY-10`: Repeated fallback latency measurements recorded (30 repetitions; 450 direct calls/locale); timeout audit PASS; live latency blocked by B-005.
- `AAY-11`: Carried ASR/NLP defects resolved and service notes updated in `docs/results.md` and `ARCHITECTURE_OVERVIEW.md`.
- `AAY-12`: Final ASR/NLP regression, gold thresholds, multilingual 45/45, and voice contract checks pass; live voice rehearsal blocked B-005/B-017; no unverified live claim.
