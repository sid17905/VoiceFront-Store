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

Sarvesh used the same merchant details for each category with `shop_name="Sarvesh Mart"`, a description, Basmati Rice at 120, Green Tea at 249.5, Cold Coffee at 0, hours `Mon-Sat 09:00-21:00`, location and both contacts. The five categories and three locales produced 15 pairs. Byte counts use UTF-8. The original notes mention three-run medians while the table labels times as means. The raw samples and exact aggregation are unavailable. Keep the reported times as historical observations.

| Category | Default bytes (en/hi/mr) | Component bytes (en/hi/mr) | Reported default ms | Reported component ms |
|---|---|---|---|---|
| food | 8162 / 8172 / 8171 | 3471 / 3471 / 3474 | 0.23 | 4.00 |
| apparel | 8521 / 8519 / 8518 | 2840 / 2833 / 2837 | 0.27 | 3.99 |
| electronics | 8409 / 8413 / 8418 | 2813 / 2810 / 2820 | 0.25 | 3.77 |
| pharmacy | 8604 / 8608 / 8598 | 4044 / 4018 / 4016 | 0.24 | 4.13 |
| services | 8269 / 8273 / 8266 | 4985 / 4948 / 4955 | 0.25 | 4.27 |
| **Total** | **125,921 bytes** | **54,335 bytes** | **0.25 ms** | **4.03 ms** |

- The component pages totaled about 57% fewer bytes in this sample. The original timing summary alone cannot establish a general performance ratio.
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

### Independent replay by Siddhesh

On `8263aa0`, use Python 3.14.3 and the [matrix test](../../services/layout-service/tests/test_layout_matrix.py). Copy `BASE_SPEC` without changing its description, location or contact. Replace the name, hours and products with the values above. Each product has only name, numeric price and INR currency. For each category, call `get_palette` and `pick_components` once. For each locale in en, hi and mr, time three calls each to `render` and `render_components` with `perf_counter_ns`. Take the median for each page and the arithmetic mean of those 15 medians per mode. Sum UTF-8 lengths for the last render of each page.

Default pages totaled 126,709 bytes and averaged 0.286 ms by this method. Component pages totaled 55,886 bytes and averaged 5.310 ms. All 30 pages preserved visible product names, ordered JSON-LD name and price pairs, the HTML language and valid local anchors. These measurements use a specified replacement sample because the original description and contact values were unavailable. They exclude browser startup, QA and delivery.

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
- The original [extraction review](PHASE_2_SARVESH_STABILIZATION_EVIDENCE.md) recorded BUG-001 and BUG-003 as P0 and BUG-002 as P1. See the [verifier recheck](PHASE_1_SARVESH_STABILIZATION_EVIDENCE.md) for F-1 through F-4. The A4 failure and B-003, B-005, B-006, B-014 and B-016 still need disposition for their respective scopes.

## Handoff

Keep default templates enabled. Finalize INT-08 before CMP-07, then INT-09 before CMP-08. The [shared decision](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-10) still needs a ranked comparison, independent evidence, usability results and human approval for activation.
