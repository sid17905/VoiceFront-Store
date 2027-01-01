# SAR-12 - Final QA/Publish Regression and Release Readiness Evidence

- **Date:** 2026-12-31
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-12` - Final QA/publish regression and release readiness confirmation

## Final Regression Results

| Check | Measured result | Classification |
|---|---|---|
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider --basetemp .tmp/sar10-qa` | `39 passed in 0.74s` | PASS |
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider --basetemp .tmp/sar10-publish` | `35 passed in 0.64s` | PASS |
| `python -m pytest tests/e2e/test_failure_propagation.py -q -p no:cacheprovider --basetemp .tmp/sar10-failure` | `8 passed, 1 warning in 1.47s` | PASS |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q -p no:cacheprovider --basetemp .tmp/sar10-e2e` | `2 passed in 49.21s` | PASS with documented Chrome-channel workaround (`B-003`) |
| `python -m pytest tests/security -q -p no:cacheprovider --basetemp .tmp/sar10-security -rs` | `89 passed, 1 skipped in 2.31s` | PASS; skip is `B-014` Docker daemon |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` | PASS |
| `git diff --check` | exit `0` | PASS |
| `docker-compose -f infra/docker/docker-compose.dev.yml config --quiet` | exit `0` | PASS (configuration only) |
| `docker info` | exit `1` | BLOCKED by `B-014` |

## Release Readiness Confirmation

- The QA suite, publish suite, failure-propagation suite, browser E2E, and security regression all pass in the current integrated state.
- A failed QA bundle cannot publish: the publish gate rejects failed QA with `409` and never calls the S3 uploader; the browser E2E additionally proves no upload file exists on the rejected path (`tests/e2e/test_versioned_publish.py:120-125` and `150-159`). The unit tests cover the same fail-closed condition in `services/publish-service/tests/test_s3_uploader.py`.
- Repair and SQLite reuse remain intact: deterministic and reused repair paths pass QA, create a new version, and preserve the original fixture (`tests/e2e/test_versioned_publish.py:137-148`).
- Error responses and logging remain intact for ASR, NLP, layout, QA, and publish (`tests/e2e/test_failure_propagation.py`).
- Browser results identify the runtime and mode: system Chrome `159.0.8154.113`, `QA_CHROMIUM_CHANNEL=chrome`, `RUN_BROWSER_PIPELINE=1`; AWS clients are explicitly stubbed.

## Unavailable Live Checks and Release Decision

The QA/publish offline and stubbed-AWS verification scope is **COMPLETED** and green. The overall release remains **PARTIAL**, not a live production sign-off, because:

- `B-006`: no human-approved AWS credentials/infrastructure or live S3/CloudFront smoke test.
- `B-014`: Docker daemon unavailable; no Compose build/container runtime proof.
- `B-016`: Terraform and AWS CLIs unavailable; no Terraform `fmt`/`validate`/`plan` execution.
- `B-003`: managed-Playwright Chromium mismatch; system Chrome channel is the documented workaround.
- `B-015`: in-memory rate limiter and trusted `X-Forwarded-For` handling remain open operational risks.

No failed bundle was observed to publish, no critical violation was ignored, and every unavailable live check is explicitly recorded. No live AWS action was performed by this task.
