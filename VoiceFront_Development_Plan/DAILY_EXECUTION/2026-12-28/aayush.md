# Daily Execution Sheet — Aayush

**Monday, 28 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer  
**Task:** `AAY-04` — NLP edge-case tests and evaluation dataset baseline  
**Priority / effort / status:** P1 / 6h / COMPLETED

> Daily note: Saturday integration and verification day.

## Daily Objective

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

## End-of-Day Report

- Completed tasks with task IDs and evidence: `AAY-04` — Added/verified NLP edge-case coverage for prompt boundaries, malformed output, upstream failure, correction retry, ungrounded facts, no-marker names and explicit timeout; added offline multilingual evaluator support and explicit audio prerequisites.
- Incomplete tasks with reason and remaining work: None in Aayush's deterministic scope; live-only checks remain blocked as noted below.
- Modified/added files: services/nlp-service/tests/integration/test_nlp_edge_cases.py, services/nlp-service/tests/integration/test_multilingual_fallback.py, scripts/evaluate_multilingual.py, data/seed/storefront_specs/multilingual.json (read-only)
- Tests executed and exact results: NLP suite -> 17 passed, 1 warning in 1.15s; offline evaluator -> development 30/30, holdout 15/15 usable in fallback.
- Commit or change reference, if available: uncommitted working tree on branch `Aayush` (no commit or push requested).
- Actual failures encountered: No failure; fixtures were not edited to force a pass.
- New findings or decisions needed: Evaluator now reports mode, partition, input set and explicit BLOCKED audio status when no manifest is supplied.
- Blockers and affected tasks/owners: B-005 for licensed audio/WER.
- Carry-forward task IDs and proposed revised date: None for deterministic Aayush work; live-only evidence remains tracked under B-005/B-009 for 2027-01-06 release review.
- Next-day requirements and handoff notes: AAY-05 multilingual ASR normalization and explicit failure behavior.
