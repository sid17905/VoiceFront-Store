# Phase 10 - Sarvesh - Comparative Study Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `d12b72e` (contains `5dbcf96`; `main` untouched)
- **Phase:** 10 - Comparative study
- **Assignments:** `CMP-07` (requires `CMP-06`, `STAB-21`) and `INT-08` (requires `INT-06`, `INT-07`, `STAB-21`).

## Dependency Status

- No `CMP-06`, `INT-06`, or `INT-07` evidence exists in `VoiceFront_Development_Plan/TRACKING/` (no `CMP-*` or `INT-*` evidence files are present).
- `STAB-21` (SQLite patch reuse) was measured in Phase 5 (`PHASE_5_SARVESH_STABILIZATION_EVIDENCE.md`), including finding `P5-4` (the patch signature hashes tag names only, so a different merchant with the same tag structure recalls the same patch).
- `CMP-07` and `INT-08` are proposed IDs; neither is registered in `scripts/verify_step.py --list`.
- **Status:** `CMP-07` = **BLOCKED** by `CMP-06`; `INT-08` = **BLOCKED** by `INT-06`/`INT-07`. Independent comparison evidence is recorded below so it is usable once the prerequisites land.

## CMP-07 - Independent Comparison (Default vs First-Approved)

No ranked mode exists in this tree: `services/layout-service/core/component_picker.py:pick_components` only accepts `variant_strategy` of `first` or `random` (lines 49-77), and `services/layout-service/routers/generate.py` calls `pick_components(spec_dict)` with the default `first` (line 94). The comparison below is therefore **default category template vs first-approved component assembly** on identical merchant fixtures; the ranked arm of `CMP-07` remains blocked on `CMP-06`.

### Fixture and method

Identical spec for every page: `shop_name="Sarvesh Mart"`, description, three products (`Basmati Rice` 120, `Green Tea` 249.5, `Cold Coffee` 0), hours `Mon-Sat 09:00-21:00`, a full location object and WhatsApp/phone contact. Five categories x three locales (`en`, `hi`, `mr`) = 15 pairs / 30 pages. Render timings are the median of 3 runs; byte counts are UTF-8 HTML length.

| Category | Default bytes (en/hi/mr) | Component bytes (en/hi/mr) | Default ms (mean) | Component ms (mean) |
|---|---|---|---|---|
| food | 8162 / 8172 / 8171 | 3471 / 3471 / 3474 | 0.23 | 4.00 |
| apparel | 8521 / 8519 / 8518 | 2840 / 2833 / 2837 | 0.27 | 3.99 |
| electronics | 8409 / 8413 / 8418 | 2813 / 2810 / 2820 | 0.25 | 3.77 |
| pharmacy | 8604 / 8608 / 8598 | 4044 / 4018 / 4016 | 0.24 | 4.13 |
| services | 8269 / 8273 / 8266 | 4985 / 4948 / 4955 | 0.25 | 4.27 |
| **Total** | **125,921 bytes** | **54,335 bytes** | **0.25 ms** | **4.03 ms** |

- Component pages are ~57% smaller in bytes but ~16x slower to render (per-section `SandboxedEnvironment.from_string` compilation in `renderer.py:render_components`).
- **Fact preservation:** 0 failures across all 30 pages for `shop_name`, description meta (exactly 1), hours text, `wa.me` WhatsApp link, all product names, exactly 1 JSON-LD block, viewport meta, and `<html lang>`. Broken local fragments: 0 in both modes for every category/locale (the renderer's `_component_fields` anchor rewrite masks raw library mismatches; see Phase 9 `CMP-05`).
- **Real-browser QA** (`services/qa-service/core/detect_engine.py:detect_violations`, Chrome, 5 viewports 320/375/768/1024/1440):

| Page | Mode | Findings | Time | Rules |
|---|---|---:|---:|---|
| food | default | 0 | 1957.6 ms | none |
| food | first-approved components | 10 | 1915.0 ms | `wcag-2.2-aa-contrast-001` x5, `wcag-2.2-aa-target-size-001` x5 |
| services | default | 0 | 1945.5 ms | none |
| services | first-approved components | 10 | 1907.1 ms | `wcag-2.2-aa-contrast-001` x5, `wcag-2.2-aa-target-size-001` x5 |

- **Finding P10-1 (CMP-07):** First-approved component pages introduce 10 accessibility findings per page that the default templates do not have (contrast and target size, one per viewport), even though DOM facts and anchors pass. This matches Phase 5 `P5-2` (target-size fixer incomplete) and shows contrast issues are also present in component mode. Component mode must not be treated as equivalent to default for release.
- Mobile checks were limited to viewport-meta presence and the QA viewports (320/375/768); no mobile Lighthouse/device run was performed. Performance checks are render time and byte size only.

### Regression check

| Command | Result |
|---|---|
| `.venv\Scripts\python.exe -m pytest services/publish-service/tests -q -p no:cacheprovider` (Phase 10 handoff regression) | `35 passed in 0.65s` |

## INT-08 - Independent Review (Ranking With/Without QA Outcomes)

- No ranking implementation exists in layout selection: `component_picker.pick_components` depends only on `spec["category"]`; it has no QA outcome, history, aggregate score, or feedback input. Repository search found no `qa_history`, `outcome`, `feedback`, `rank`, or `score` usage in `services/layout-service`.
- `services/qa-service/core/sort_engine.py:rank_failure_risk` (lines 13-24) ranks **QA rules** by observed failure frequency from `qa_history`; it does not rank storefront patterns or templates. `learn_engine.py` learns patch reuse keyed by structure signature (measured as `STAB-21` in Phase 5).
- **Fresh QA is mandatory:** `services/publish-service/routers/publish.py` calls `_server_side_qa_passed_check` (lines 31-54, 67-68) on the stored bundle before upload, and `services/qa-service/routers/qa.py:run_qa` always executes a fresh `detect_violations` on the supplied HTML (lines 90-91). Phase 8 E2E confirmed publishing fails closed when QA does not pass.
- There is no ranking model, so there is no merchant-data or holdout-outcome tuning to inspect; the exclusion requirement cannot be violated because the feature is absent. `INT-08` is **NOT IMPLEMENTED** and remains **BLOCKED** on `INT-06` and `INT-07`.

## Blockers

- Missing prerequisite evidence: `CMP-06`, `INT-06`, `INT-07`.
- No ranked selection mode; only default vs first-approved could be compared.
- First-approved component pages fail browser QA on contrast and target-size (`P10-1`); raw library anchor mismatches are masked at render time (Phase 9); `STAB-21` `P5-4` signature weakness remains.
- Existing project blockers: `BUG-001/002/003` (P0 extraction), `A4` red proof, verifier findings `F-1..F-4`, `B-003`, `B-005`, `B-006`, `B-014`, `B-016`.

## Next Eligible Task

Phase 10 shared exit: record human approval or keep templates enabled. `CMP-08` (requires `CMP-07`, usability evidence) and `INT-09` (requires `INT-08`, `CMP-07`) cannot proceed until `CMP-06`, `INT-06`, `INT-07` evidence exists and the ranked comparison is run. All Sarvesh Phase 0-10 assignments are now recorded; hand off to Siddhesh for main integration.
