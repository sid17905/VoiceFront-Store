# SAR-07 - Browser QA and Versioned Publish Smoke Evidence

- **Date:** 2026-12-30
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-07` - Browser QA report and controlled publish smoke evidence

## Verified Scope

- Real-browser matrix: `tests/e2e/test_versioned_publish.py::test_localized_template_matrix`
- Versioned publish/repair E2E: `tests/e2e/test_versioned_publish.py::test_versioned_storefront_publish_and_repair`
- Browser/runtime: system Google Chrome 159.0.8154.113 selected with `QA_CHROMIUM_CHANNEL=chrome`; Playwright 1.62.0; local axe-core 4.14.0.
- Matrix coverage: locales `en`, `hi`, `mr`; categories `food`, `apparel`, `electronics`, `pharmacy`, `services`; viewport widths `320`, `375`, `768`, `1024`, `1440` from `DEFAULT_VIEWPORT_WIDTHS` in `services/qa-service/core/detect_engine.py:42`.

## Measured Results

| Command | Result |
|---|---|
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q -p no:cacheprovider --basetemp .tmp/sar07-e2e-verify` | `2 passed in 47.84s` |
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider` | `39 passed` |
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed` |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` |
| `ruff check --select E9,F63,F7,F82 services/qa-service/core/detect_engine.py tests/security/test_container_hardening.py` | `All checks passed!` |

## Behavior Verified by E2E

- Publishing a failed QA fixture is rejected with `409` and no upload occurs (`tests/e2e/test_versioned_publish.py:120-125`).
- Publishing an audited version returns `200`, a versioned live URL, and uploads bytes equal to the audited HTML UTF-8 bytes (`tests/e2e/test_versioned_publish.py:127-135`).
- Deterministic repair and SQLite reused repair both pass QA, produce a new version ID, preserve the original fixture, and retain the expected content (`tests/e2e/test_versioned_publish.py:137-148`).
- An unavailable QA service is rejected with `502` and no upload occurs (`tests/e2e/test_versioned_publish.py:150-159`).
- The localized browser matrix reports no critical findings across the measured locale/category/viewport combinations (`tests/e2e/test_versioned_publish.py:162-211`).

## AWS Scope and Blocker

- AWS path is **stub-only** in this evidence: `PUBLISH_WITH_STUB_AWS` replaces the S3 and CloudFront clients in `tests/e2e/test_versioned_publish.py:23-43`.
- A live AWS smoke test was **not run**. Human-approved credentials, bucket/CloudFront state, and execution approval are unavailable; this remains recorded in `BLOCKER_LOG.md` as `B-006`.
- No live S3, CloudFront, or production URL claim is made from this audit.
