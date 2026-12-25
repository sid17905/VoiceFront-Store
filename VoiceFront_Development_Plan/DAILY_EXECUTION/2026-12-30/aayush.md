# Daily Execution Sheet — Aayush

**Wednesday, 30 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-06` — Fallback multilingual extraction and fixture evaluation  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Continue multilingual, persistence-decision and client work.

## Daily Objective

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
| Status | NOT STARTED |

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
