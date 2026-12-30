# Daily Execution Sheet — Dhiren

**Monday, 28 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-04` — Component-mode decision and full layout matrix  
**Priority / effort / status:** P0 / 6h / COMPLETED

> Daily note: Saturday integration and verification day.

## Daily Objective

Validate all categories and locales in both supported rendering paths and record the deployment-mode decision.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 28 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `DHI-04` |
| Task title | Component-mode decision and full layout matrix |
| Module | M04 Layout |
| Priority | P0 |
| Estimated effort | 6h |
| Status | COMPLETED |

## Detailed Implementation Steps

Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.

1. Run category x locale rendering matrix.
2. Validate required links and JSON-LD.
3. Count and group approved variants by section/category.
4. Record whether LAYOUT_APPROVED_COMPONENTS should remain 0 or become 1.

## Exact Relevant File Paths

- `services/layout-service/core/component_picker.py`
- `services/layout-service/core/renderer.py`
- `services/layout-service/templates`
- `data/component-library`
- `infra/docker/docker-compose.dev.yml`

## Functions and Modules Involved

- `pick_components()`
- `has_components()`
- `render()`
- `render_components()`

## Dependencies

- DHI-03

## Potential Failures to Check Before Starting

- Component-mode output differs from monolith unexpectedly
- Some tile labels remain English
- JSON-LD duplicates or escapes incorrectly

## Integration Requirements

M1 checkpoint; informs Compose default and Sarvesh QA.

SAR-03 and SAR-07 use both rendering modes in QA.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-04` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M04 Layout. Title: Component-mode decision and full layout matrix.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service/core/component_picker.py, services/layout-service/core/renderer.py, services/layout-service/templates, data/component-library, infra/docker/docker-compose.dev.yml.
Relevant functions/modules: pick_components(), has_components(), render(), render_components().

Implement the following:
1. Run category x locale rendering matrix.
2. Validate required links and JSON-LD.
3. Count and group approved variants by section/category.
4. Record whether LAYOUT_APPROVED_COMPONENTS should remain 0 or become 1.

Expected behavior: Validate all categories and locales in both supported rendering paths and record the deployment-mode decision. Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Component-mode output differs from monolith unexpectedly
- Some tile labels remain English
- JSON-LD duplicates or escapes incorrectly

Testing requirements:
- python -m pytest tests -q from services/layout-service
- Local render matrix script using public renderer functions

Acceptance criteria:
- All 15 category/locale combinations render
- Each category has approved variants for all four sections
- Decision is recorded in change/blocker log

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-04` owned by Dhiren.
Title: Component-mode decision and full layout matrix (module M04 Layout).

Inspect the implementation in these files:
- services/layout-service/core/component_picker.py
- services/layout-service/core/renderer.py
- services/layout-service/templates
- data/component-library
- infra/docker/docker-compose.dev.yml

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/layout-service
- Local render matrix script using public renderer functions

Acceptance criteria to verify:
- All 15 category/locale combinations render
- Each category has approved variants for all four sections
- Decision is recorded in change/blocker log

Failure modes to probe:
- Component-mode output differs from monolith unexpectedly
- Some tile labels remain English
- JSON-LD duplicates or escapes incorrectly

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Layout matrix result
- Component inventory
- Deployment-mode recommendation

## Acceptance Criteria

- All 15 category/locale combinations render
- Each category has approved variants for all four sections
- Decision is recorded in change/blocker log

## Testing Requirements

- python -m pytest tests -q from services/layout-service
- Local render matrix script using public renderer functions

## End-of-Day Reporting Format

Submit this report at end of day:

- Completed tasks with task IDs and evidence: `DHI-04` completed. Both monolithic and component-mode rendering passed the full 5-category x 3-locale matrix (`30` page renders). All `84` component-library files are `APPROVED` and every category has approved variants for all four sections. The all-variant hi/mr audit found and fixed the remaining English component label `In-store Pickup & Delivery`; only merchant-supplied test content remains ASCII. Evidence: `VoiceFront_Development_Plan/TRACKING/DHI-04_LAYOUT_MATRIX.md` and `services/layout-service/tests/test_layout_matrix.py`.
- Incomplete tasks with reason and remaining work: None for `DHI-04`.
- Modified/added files: `services/layout-service/core/renderer.py`, `services/layout-service/tests/test_layout_matrix.py`, `VoiceFront_Development_Plan/TRACKING/DHI-04_LAYOUT_MATRIX.md`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`, `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`, and this daily sheet. `infra/docker/docker-compose.dev.yml` remains unchanged because its default is already `0`.
- Tests executed and exact results: `uv run --python 3.12 --with "pytest==8.3.3" --with "fastapi==0.115.0" --with "pydantic==2.9.2" --with "jinja2==3.1.4" python -m pytest tests -q` from `services/layout-service` -> `9 passed`; `python -m pytest tests/test_layout_matrix.py -q` -> `2 passed`; `python -m pytest tests/layout -q` from repository root -> `49 passed`; Ruff on changed DHI-04 Python files -> `All checks passed!`; compile check passed.
- Commit or change reference, if available: DHI-04 changes are in the working tree, not committed.
- Actual failures encountered: One approved hero variant retained the English label `In-store Pickup & Delivery` in hi/mr; fixed in the in-memory localization map and re-audited. Component mode also lacks monolithic meta description and has nav anchor parity gaps (`#hours` and services `#products`/`#services`).
- New findings or decisions needed: Keep `LAYOUT_APPROVED_COMPONENTS=0` as the Compose default. Component mode remains available explicitly for QA/matrix testing until metadata and anchor parity are closed.
- Blockers and affected tasks/owners: None blocking `DHI-04`; component-mode enablement is deferred by decision.
- Carry-forward task IDs and proposed revised date: None for `DHI-04`; `DHI-05` remains next on the Dhiren plan.
- Next-day requirements and handoff notes: Compose default remains monolithic. Sarvesh can exercise component mode with `LAYOUT_APPROVED_COMPONENTS=1`; any future default flip requires closing the parity findings recorded in `DHI-04_LAYOUT_MATRIX.md`.
