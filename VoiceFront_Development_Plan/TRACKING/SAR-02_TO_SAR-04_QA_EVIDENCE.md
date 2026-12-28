# SAR-02 to SAR-04 — QA, Repair and Publish Evidence

- **Date:** 2026-12-25
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Scope:** Deterministic browser fixtures, QA rule coverage, repair confirmation, and byte-identical publication verification.

## SAR-02 — Deterministic Browser Fixture Handling and Publish QA Gate

- `_install_resource_policy()` in `services/qa-service/core/detect_engine.py` aborts non-inline external requests and preserves each blocked URL as a visible finding through `_run_custom_checks()`.
- `page.set_content(..., wait_until="load", timeout=12_000)` bounds page load time.
- `services/publish-service/routers/publish.py` validates the QA report shape and fails closed: failed QA returns `409 PUBLISH_QA_NOT_PASSED`; QA unavailability or malformed/unavailable results return `502 PUBLISH_QA_UNAVAILABLE`; neither path calls `publish_storefront()`.
- `services/qa-service/tests/unit/test_detect_engine.py` covers external-resource abort, inline-resource continuation, browser-channel selection, and fail-closed browser errors.
- `tests/e2e/test_versioned_publish.py` covers the live HTTP matrix with stubbed AWS.

## SAR-03 — QA Rule Coverage Audit

All 19 active JSON files under `data/constraint-rules/` map to an implementation:

| Engine | Count | Rule mapping |
|---|---:|---|
| axe-core | 10 | `structural-table-headers-001`, `wcag-2.2-aa-alt-text-001`, `wcag-2.2-aa-aria-landmark-001`, `wcag-2.2-aa-color-only-001`, `wcag-2.2-aa-contrast-001`, `wcag-2.2-aa-form-label-001`, `wcag-2.2-aa-heading-order-001`, `wcag-2.2-aa-lang-attr-001`, `wcag-2.2-aa-link-text-001`, `wcag-2.2-aa-page-title-001` |
| custom | 9 | `structural-broken-image-001`, `structural-console-error-001`, `structural-duplicate-id-001`, `structural-empty-link-001`, `structural-storefront-actions-001`, `structural-viewport-meta-001`, `structural-viewport-overflow-001`, `wcag-2.2-aa-focus-visible-001`, `wcag-2.2-aa-target-size-001` |

- `_run_custom_checks()` now raises `QA_RULE_NOT_IMPLEMENTED` for an unknown custom check instead of silently skipping it.
- `services/qa-service/tests/unit/test_rules.py` verifies the 19-rule inventory, the 10/9 engine split, unique axe mappings, and fail-closed unknown checks.
- Direct browser audit with `QA_CHROMIUM_CHANNEL=chrome`:
  - `fixture-good.html`: 10 findings (broken external image + blocked-resource error at each of 5 viewports).
  - `fixture-bad.html`: 65 findings across 5 viewports, including broken image, console/blocked resource, duplicate id, empty link, viewport meta, overflow, alt text, landmark, contrast, focus, lang, page title, and target size.
- **Scope decision:** keep the release scope at 19 verified rules. Expanding toward the abstract 50-rule target requires explicit scope approval and new rule fixtures; no unimplemented rule is counted as passing.

## SAR-04 — Repair Confirmation and Byte-Identical Publication

- `services/qa-service/routers/qa.py` re-audits any candidate repair, compares violation multisets, and verifies `_storefront_facts()` (body text, links, and JSON-LD metadata) before storing or learning a repair.
- `services/qa-service/tests/unit/test_qa_repair_contract.py` verifies:
  - confirmed repair stores a new repaired version and sets `X-Storefront-Version`;
  - a repair that introduces a new finding is rejected and not stored;
  - storefront copy and contact links are preserved;
  - unsupported rules remain `manual` and are never claimed as repaired.
- `services/publish-service/tests/test_s3_uploader.py` verifies uploaded `Body` bytes equal the audited UTF-8 HTML bytes, and failed/unavailable QA never calls `publish_storefront()`.
- `tests/e2e/test_versioned_publish.py` verifies the repaired bundle version header, byte-identical S3 upload, 409 failed-QA rejection, and 502 unavailable-QA rejection.

## Commands and Results (Sarvesh branch)

| Command | Result |
|---|---|
| `python -m pytest tests -q` from `services/qa-service` | `33 passed` |
| `python -m pytest tests -q` from `services/publish-service` | `18 passed` |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q --basetemp .pytest-e2e-tmp` | `2 passed` |
| Direct fixture audit with `QA_CHROMIUM_CHANNEL=chrome` | `fixture-good.html`: 10 findings; `fixture-bad.html`: 65 findings |
| `ruff check --select E9,F63,F7,F82` on changed Python files | `All checks passed!` |

## Environment Notes

- Browser proof used system Google Chrome via `QA_CHROMIUM_CHANNEL=chrome` and pinned `axe-core@4.14.0` in ignored `services/qa-service/node_modules/`.
- Windows pytest default temp directories were not writable in this environment; the E2E was run with a workspace-local `--basetemp`.
- Full five-service dependency resolution has a pre-existing Playwright constraint conflict (`layout-service` requires `>=1.49.1`, QA pins `1.47.0`); this was not changed in SAR-02..04.

## Integration verification — main (2026-12-26)

After integrating the branch changes into `main`, the following commands were measured on 2026-12-26 (workspace-local `--basetemp`, `-p no:cacheprovider`):

| Command | Result |
|---|---|
| `python -m pytest tests -q` from `services/qa-service` | `33 passed` |
| `python -m pytest tests -q` from `services/publish-service` | `18 passed` |
| `python -m pytest tests/contract -q` from repository root | `63 passed` |
| `python -m pytest tests -q` from repository root | `168 passed, 3 skipped` |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q --basetemp .tmp/e2e -p no:cacheprovider` | `2 passed` (142.96s) |

The browser E2E was rerun on `main` during this integration pass (`2 passed`). The direct fixture audit counts above (`fixture-good.html`: 10 findings; `fixture-bad.html`: 65 findings) remain Sarvesh's branch evidence and were not re-measured separately during integration.
