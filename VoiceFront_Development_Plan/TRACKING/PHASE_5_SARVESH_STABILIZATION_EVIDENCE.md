# Phase 5 - Sarvesh - Rendering and Verified Repair Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `8268e6f` (contains `5dbcf96`; `main` untouched)
- **Phase:** 5 - Rendering and verified repair
- Sarvesh coordinates STAB-19 after Dhiren’s STAB-18 and STAB-21 after Aayush’s STAB-20. These measurements support independent review while both dependencies remain open.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider` | `39 passed in 0.94s`; exit `0` | PASS |
| `python -m pytest services/qa-service/tests/integration/test_repair_latency.py -s -q -p no:cacheprovider` | `Median repair latency: 0.00 ms`; `1 passed`; exit `0` | PASS (local fixer only) |
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.79s`; exit `0` | PASS |
| Real browser audit, `fixture-good.html` (`QA_CHROMIUM_CHANNEL=chrome`) | `10` findings in `4719 ms`: `structural-broken-image-001` (5), `structural-console-error-001` (5) | Measured |
| Real browser audit, `fixture-bad.html` | `65` findings in `1719 ms` = 13 rules x 5 viewports | Measured |
| `repair_document(fixture-bad, detected rules)` | `15.0 ms`; re-audit `40` findings in `1688 ms` | Measured |

## STAB-19 - 19 Active Rule Audit

**Replay by Siddhesh at `8263aa0`** · From `services/qa-service`, make the root `packages` directory importable, set `QA_CHROMIUM_CHANNEL=chrome` and point `QA_AXE_CORE_PATH` at the local axe-core 4.14.0 script. Use `core.detect_engine.load_rules()` once. Read the unchanged `fixture-good.html` and `fixture-bad.html` under `data/seed/rendered_bundles`. Run `detect_violations(html, rules=rules)` on each at the default widths 320, 375, 768, 1024 and 1440. Pass the bad page and the set of detected rule IDs to `core.repair_engine.repair_document`. Audit the returned HTML again and group findings by rule ID.

The replay loaded 19 rules and reproduced 10, 65 and 40 findings respectively. Five target-size findings remained and five new storefront-action findings appeared. The comparison describes a rejected candidate. None of these counts establishes a passing repair.

Inventory verified by `load_rules()` and `test_active_rule_inventory_is_19...`: 19 rules, 10 axe-core + 9 custom. "Auto" = deterministic fixer in `services/qa-service/core/repair_engine.py:FIXERS`; "Manual" = `MANUAL_RULES` or no fixer (`fixer is None`). Violating counts are per 5 viewport widths.

| # | Rule ID | Purpose / WCAG | Severity | Violating fixture | Clean fixture | False-positive case | Outcome | Before -> after (re-audit) |
|---:|---|---|---|---|---|---|---|---|
| 1 | `structural-broken-image-001` | no broken image src | critical | `fixture-bad` (5) | none offline-clean | `fixture-good` external image blocked -> 5 findings | Manual (no fixer) | 5 -> 5 |
| 2 | `structural-console-error-001` | no console/page errors | critical | `fixture-bad` (5) | none offline-clean | `fixture-good` external image abort -> 5 findings | Manual (no fixer) | 5 -> 5 |
| 3 | `structural-duplicate-id-001` | no duplicate ids | major | `fixture-bad` (5) | `fixture-good` (0) | duplicate ids are real | Auto (deterministic) | 5 -> 0 (confirmed) |
| 4 | `structural-empty-link-001` | no empty links | minor | `fixture-bad` (5) | `fixture-good` (0) | none observed | Auto (deterministic) | 5 -> 0, but introduces `storefront-actions` (see P5-3) |
| 5 | `structural-storefront-actions-001` | anchors/tel/wa.me resolve | major | none in seed; appears after empty-link fix (5) | `fixture-good` (0) | `#contact` target absent | Manual (no fixer) | 0 -> 5 (new) |
| 6 | `structural-table-headers-001` | table headers (axe `th-has-data-cells`) | minor | none in seed | none in seed | n/a | Manual (no fixer) | not exercised |
| 7 | `structural-viewport-meta-001` | viewport meta present | major | `fixture-bad` (5) | `fixture-good` (0) | none observed | Manual (no fixer) | 5 -> 5 |
| 8 | `structural-viewport-overflow-001` | no horizontal overflow | critical | `fixture-bad` (5) | `fixture-good` (0) | none observed | Manual (no fixer) | 5 -> 5 |
| 9 | `wcag-2.2-aa-alt-text-001` | 1.1.1 image alt text | critical | `fixture-bad` (5) | `fixture-good` (0) | none observed | Auto (deterministic) | 5 -> 0 (confirmed) |
| 10 | `wcag-2.2-aa-aria-landmark-001` | 1.3.1 main landmark | minor | `fixture-bad` (5) | `fixture-good` (0) | none observed | Manual | 5 -> 5 |
| 11 | `wcag-2.2-aa-color-only-001` | 1.4.1 colour not sole cue | minor | none in seed | none in seed | n/a | Manual | not exercised |
| 12 | `wcag-2.2-aa-contrast-001` | 1.4.3 contrast ratio | critical | `fixture-bad` (5) | `fixture-good` (0) | none observed | Manual | 5 -> 5 |
| 13 | `wcag-2.2-aa-focus-visible-001` | 2.4.7 focus indicator | major | `fixture-bad` (5) | `fixture-good` (0) | none observed | Auto (deterministic) | 5 -> 0 (confirmed) |
| 14 | `wcag-2.2-aa-form-label-001` | 1.3.1 form input label | critical | none in seed | none in seed | n/a | Manual | not exercised |
| 15 | `wcag-2.2-aa-heading-order-001` | 1.3.1 heading hierarchy | major | none in seed | none in seed | n/a | Manual | not exercised |
| 16 | `wcag-2.2-aa-lang-attr-001` | 3.1.1 html lang | major | `fixture-bad` (5) | `fixture-good` (0) | none observed | Auto (deterministic) | 5 -> 0 (confirmed) |
| 17 | `wcag-2.2-aa-link-text-001` | 2.4.4 link text meaningful | minor | none in seed | none in seed | n/a | Manual | not exercised |
| 18 | `wcag-2.2-aa-page-title-001` | 2.4.2 page title | major | `fixture-bad` (5) | `fixture-good` (0) | none observed | Auto (deterministic) | 5 -> 0 (confirmed) |
| 19 | `wcag-2.2-aa-target-size-001` | 2.5.8 tap target min size | minor | `fixture-bad` (5) | `fixture-good` (0) | none observed | Auto (deterministic) | 5 -> 5 (fixer reported applied, re-audit still flags; see P5-2) |

`D-19` remains a no-critical release gate; this table is not a full WCAG 2.2 AA assessment (contrast, heading semantics, form labels and link text stay manual).

### STAB-19 Findings

- **P5-1** · The good fixture requests an external image. Blocking that request really does leave a missing image and console errors. Keep this resource-policy case distinct from a clean offline example.
- **P5-2 (STAB-19/STAB-20):** `_fix_target_size` (`repair_engine.py:_TARGET_CSS`) adds `min-width/min-height: 24px` to `a, button, ...` but does not set `display: inline-block`; inline anchors and the 10px `.tiny-btn` remain flagged, so the fixer reports `repaired=True` yet re-audit still finds `wcag-2.2-aa-target-size-001`.
- **P5-3 (STAB-20):** the empty-link fixer rewrites `href=""` to `#contact`; when the page has no `#contact` element this introduces a new `structural-storefront-actions-001` finding. `run_qa` correctly rejects the candidate because `after - previous` is non-empty (`services/qa-service/routers/qa.py:108-117`), so the acceptance gate holds; the fixer alone would regress.
- **Fixture coverage** · Five rules had no violating example in the two original fixtures. They cover table headers, color-only cues, form labels, heading order and link text. The storefront-action violation appeared only in the repaired candidate.

## STAB-21 - SQLite Patch Reuse (measured)

Isolated `QA_HISTORY_PATH` temp DB; `learn_patch` / `recalled_patches` / `history`:

| Scenario | Measured result |
|---|---|
| First occurrence | recall `set()`, `0.00 ms`; after `learn_patch(..., "deterministic")` `known_fixes = {alt-text: 1}` |
| Repeat | recall `{alt-text}`, `0.00 ms` |
| Confirmed reuse | after `learn_patch(..., "reused")` `known_fixes = {alt-text: 2}`; `verified_patches.uses = 1` |
| Unsupported rule | recall `set()`; `learn_patch("not-a-rule")` no-op, `known_fixes` unchanged |
| Stale row | covered by `test_stale_unsupported_rows_in_patch_table_are_never_reused` (unit test) |
| Restart (fresh import) | `known_fixes = {alt-text: 2}` persisted |
| Corruption | recall `set()`, history `{}`, known `{}` (graceful) |
| Unavailable path (directory) | recall `set()`, history `{}`, known `{}` (graceful) |
| Locked (`BEGIN EXCLUSIVE`) | recall `set()` after `7485 ms` (sqlite `timeout=5s`); graceful, but a ~7.5 s stall |
| Separate merchants | **P5-4:** `_signature` (`learn_engine.py:14-18`) hashes tag names only (`PATCH_REVISION` + tag list), so a different merchant with the same tag structure recalled the same patch; a different structure did not. No page copy is stored. |

## Blockers / Dependencies

- The [Phase 5 tracker](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-5) still requires STAB-18 and STAB-20 before the respective dependent checks can close.
- `B-003`, `B-006`, `B-014`, `B-016` remain.

## Handoff

Sarvesh should verify connection cleanup alongside the SQLite checks. The [Windows recovery recheck](PHASE_8_SARVESH_STABILIZATION_EVIDENCE.md) observed a temporary database handle that remained open until garbage collection. The [publishing observations](PHASE_6_SARVESH_STABILIZATION_EVIDENCE.md) remain conditional on STAB-21.
