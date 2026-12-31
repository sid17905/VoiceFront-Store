# SAR-10 - Integrated Browser and Failure-Path QA Evidence

- **Date:** 2026-12-31
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-10` - Integrated browser/failure-path verification and final QA report

## Verified Scope

- QA service: `services/qa-service/tests`
- Publish service: `services/publish-service/tests`
- Browser and versioned publish/repair E2E: `tests/e2e/test_versioned_publish.py`
- Failure propagation: `tests/e2e/test_failure_propagation.py`
- Security regression: `tests/security`

## Measured Results

| Command | Result |
|---|---|
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider --basetemp .tmp/sar10-qa` | `39 passed in 0.74s`; exit `0` |
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider --basetemp .tmp/sar10-publish` | `35 passed in 0.64s`; exit `0` |
| `python -m pytest tests/e2e/test_failure_propagation.py -q -p no:cacheprovider --basetemp .tmp/sar10-failure` | `8 passed, 1 warning in 1.47s`; exit `0` |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q -p no:cacheprovider --basetemp .tmp/sar10-e2e` | `2 passed in 49.21s`; exit `0` |
| `python -m pytest tests/security -q -p no:cacheprovider --basetemp .tmp/sar10-security -rs` | `89 passed, 1 skipped in 2.31s`; exit `0` |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` |

## Browser and Failure Evidence

- Browser/runtime: system Google Chrome `159.0.8154.113` selected with `QA_CHROMIUM_CHANNEL=chrome`; Playwright `1.62.0`; local axe-core `4.14.0`.
- The browser matrix in `tests/e2e/test_versioned_publish.py:162-211` covers locales `en`, `hi`, `mr`; categories `food`, `apparel`, `electronics`, `pharmacy`, `services`; and all configured viewport widths. It reported no critical findings.
- The versioned publish/repair test (`tests/e2e/test_versioned_publish.py:82-159`) verifies: failed QA returns `409` with no upload; audited publish returns a versioned URL and exact uploaded bytes; deterministic and SQLite-reused repair paths produce a new version while preserving the original; unavailable QA returns `502` with no upload.
- The failure suite (`tests/e2e/test_failure_propagation.py`) verifies ASR/NLP/layout/QA/publish error propagation and logs, publish blocking before upload, auth/rate-limit gates, and no secret leakage.
- The one skipped security test is `tests/security/test_container_hardening.py:121`, which explicitly skips when the Docker daemon is unavailable (`B-014`).
- No critical QA violation is ignored by the no-critical gate; the passing and failing cases are covered by the QA suite and the browser/publish E2E.

## Environment Classification

- Initial failure-propagation execution inside the restricted sandbox stalled at `asyncio.to_thread`; rerunning the same command outside the sandbox completed `8 passed, 1 warning`. This is classified as a sandbox/runtime limitation, not a product failure.
- Docker runtime was not exercised because `docker info` exited `1` with no daemon at `npipe:////./pipe/docker_engine`; this is the existing `B-014` environment blocker.
- Live AWS was not exercised. The browser E2E replaces S3 and CloudFront clients with stubs (`tests/e2e/test_versioned_publish.py:23-43`), so no live AWS claim is made.

## Decision

SAR-10 acceptance criteria are met for all runnable checks: measured counts match the commands, environment failures are separated from product failures, and the no-critical gate is exercised. No new reproducible QA/publish product defect was found in the integrated `main` state. `B-003`, `B-006`, and `B-014` remain explicit environment/proof limitations.
