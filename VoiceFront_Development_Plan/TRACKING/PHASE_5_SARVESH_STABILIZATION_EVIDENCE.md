# Phase 5 - Sarvesh - Rendering and Verified Repair Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `8268e6f` (contains `5dbcf96`; `main` untouched)
- **Phase:** 5 - Rendering and verified repair
- **Assignment:** Owned checks STAB-19 (audit the 19 active QA rules) and STAB-21 (SQLite patch reuse). Both formally depend on STAB-18 / STAB-20 (Dhiren), whose evidence is not present in this tree; independent measurements below are recorded as such and do not claim the dependency is closed.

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

- **P5-1 (STAB-18, owner Dhiren):** `data/seed/rendered_bundles/fixture-good.html` is not offline-clean: its external `https://via.placeholder.com/150` image is aborted by the resource policy, producing `structural-broken-image-001` + `structural-console-error-001` (10 findings). It is a false-positive case for those two rules and should not be used as a clean baseline without an offline image.
- **P5-2 (STAB-19/STAB-20):** `_fix_target_size` (`repair_engine.py:_TARGET_CSS`) adds `min-width/min-height: 24px` to `a, button, ...` but does not set `display: inline-block`; inline anchors and the 10px `.tiny-btn` remain flagged, so the fixer reports `repaired=True` yet re-audit still finds `wcag-2.2-aa-target-size-001`.
- **P5-3 (STAB-20):** the empty-link fixer rewrites `href=""` to `#contact`; when the page has no `#contact` element this introduces a new `structural-storefront-actions-001` finding. `run_qa` correctly rejects the candidate because `after - previous` is non-empty (`services/qa-service/routers/qa.py:108-117`), so the acceptance gate holds; the fixer alone would regress.
- **No violating fixture in the seed set** for 6 rules: `structural-table-headers-001`, `wcag-2.2-aa-color-only-001`, `wcag-2.2-aa-form-label-001`, `wcag-2.2-aa-heading-order-001`, `wcag-2.2-aa-link-text-001` (and `structural-storefront-actions-001` only appears post-repair). Their detection is covered by unit mocks, not a real browser fixture.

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

- STAB-18 and STAB-20 evidence from Dhiren is not present in this tree; STAB-19/STAB-21 are recorded as independent measurements with the dependency still open.
- `B-003`, `B-006`, `B-014`, `B-016` remain.

## Next Eligible Task

Phase 6 (Publishing and deployment): STAB-22 is blocked by `B-014` (Docker); STAB-23 checks audited bytes and failure paths; STAB-24 is blocked by `B-006`/`B-016`.
