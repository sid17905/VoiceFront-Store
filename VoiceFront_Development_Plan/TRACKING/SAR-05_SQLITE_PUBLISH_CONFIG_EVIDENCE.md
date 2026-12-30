# SAR-05 â€” SORT/LEARN SQLite Verification and Publish Configuration Validation

- **Date:** 2026-12-28
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Scope:** QA history/learning persistence boundaries, ranking and reuse verification, and fail-closed publish configuration.

## Implementation Evidence

### QA SQLite history and learned patches

- `services/qa-service/core/history.py`
  - `_resolve_path()` reads `QA_HISTORY_PATH` at call time instead of freezing it at import; unset or blank values use the service-local `qa_history.db`.
  - `_connect()` creates the parent directory, closes a failed connection, and surfaces SQLite/OS errors to callers.
  - `record_violations()`, `load_history()`, `record_fix()` and `known_fixes()` catch `(sqlite3.Error, OSError)` and fail soft so QA history is never a hard dependency.
- `services/qa-service/core/learn_engine.py`
  - `recalled_patches()` and `learn_patch()` catch `(sqlite3.Error, OSError)`.
  - `recalled_patches()` only returns rules that are both requested and present in `FIXERS`; stale rows for unsupported rules are ignored.
  - `learn_patch()` refuses unsupported rules and writes only verified patches.
- `services/qa-service/core/sort_engine.py`
  - `rank_failure_risk()` orders by descending historical failure count and preserves input order on ties.
  - `risk_scores()` returns stable integer scores for each configured rule.
- Storage ownership: QA remains the sole writer of `rule_failures`, `fix_store` and `verified_patches` in its SQLite database; no other service imports or writes these tables.

### Publish configuration validation

- `services/publish-service/routers/publish.py`
  - `publish()` validates `PUBLISH_DOMAIN`, `PUBLISH_S3_BUCKET`, `PUBLISH_CLOUDFRONT_DIST_ID` and `PUBLISH_AWS_REGION` before calling `publish_storefront()`.
  - Missing or invalid values raise `PUBLISH_NOT_CONFIGURED` with status `503`.
  - `PUBLISH_AWS_REGION` is required rather than silently defaulted in the router, matching the plan requirement that incomplete configuration fails closed.
- `services/publish-service/core/s3_uploader.py`
  - Direct `publish_storefront()` calls retain the existing guard that rejects missing S3/CloudFront configuration.
- `tests/e2e/test_versioned_publish.py` and `tests/e2e/test_integration_checkpoint.py`
  - Sarvesh's stubbed-AWS E2E environments explicitly set `PUBLISH_AWS_REGION=ap-south-1`; no AWS network calls are made.

## Tests and Results

| Command | Result |
|---|---|
| `python -m pytest tests -q` from `services/qa-service` | `39 passed` |
| `python -m pytest tests -q` from `services/publish-service` | `26 passed` |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py::test_versioned_storefront_publish_and_repair -q -p no:cacheprovider --basetemp .tmp/sar05-e2e` | `1 passed` |
| `ruff check --select E9,F63,F7,F82` on changed Python files | `All checks passed!` |

## Verified Failure Paths

- Corrupt SQLite file returns empty history and empty recalled patches; recording calls do not raise.
- Unwritable database path does not crash history or learning.
- A locked database does not crash history reads/writes; calls return safely.
- A stale row for an unsupported rule is never returned by `recalled_patches()`.
- Missing/blank/invalid domain, bucket, distribution or region raises `503 PUBLISH_NOT_CONFIGURED` and never calls `publish_storefront()`.

## Environment Notes

- Browser E2E uses system Google Chrome via `QA_CHROMIUM_CHANNEL=chrome` and ignored pinned `axe-core@4.14.0`.
- Escalated Windows runs need a workspace-local pytest `--basetemp` because the system temp directory is not accessible under the sandbox.
- Locked-database behavior is verified by a zero-timeout SQLite connection with an exclusive transaction; no data is left modified.
