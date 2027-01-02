# Phase 0 - Sarvesh - Carry-forward Stabilization Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `5dbcf96` (fast-forwarded from `origin/main`; `main` untouched)
- **Phase:** 0 - Carry-forward
- **Assignment:** Repeat the SAR-10 release path on the revised client, refresh SAR-11/SAR-12, review AAY/DHI carry-forward work from the QA/repair/publishing perspective, run `services/publish-service/tests` regression.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 1.09s`; exit `0` | PASS |
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider` | `39 passed in 1.53s`; exit `0` | PASS |
| `python -m pytest tests/e2e/test_failure_propagation.py -q -p no:cacheprovider` | `8 passed, 1 warning in 2.67s`; exit `0` | PASS |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q -p no:cacheprovider` | `2 passed in 50.30s`; exit `0` | PASS (Chrome-channel workaround, `B-003`) |
| `python -m pytest tests/security -q -p no:cacheprovider -rs` | `96 passed, 1 skipped in 3.84s`; exit `0` | PASS; skip is `B-014` Docker daemon |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift`; exit `0` | PASS |

## Environment Classification

- Python `3.12.13`; Node `v24.14.0`; system Google Chrome `159.0.8154.113` selected with `QA_CHROMIUM_CHANNEL=chrome`.
- `flutter` is **absent** on this host; the revised Flutter client was reviewed statically (no `F1`/widget-test run here). This is an environment limitation, not a product failure.
- `docker info` exited `1` (no Docker daemon) -> `B-014`. `docker-compose -f infra/docker/docker-compose.dev.yml config --quiet` exited `0` (configuration only).
- `terraform` and `aws` CLIs are **absent** -> `B-016`.
- Live AWS was not exercised; browser E2E replaces S3/CloudFront with stubs -> `B-006`.

## QA / Repair / Publish Review of Carry-forward Work

- **DHI-11 (`services/layout-service/core/renderer.py`, commit `2e5bc40`)**: component-mode rendering now uses `product.price_display` (same formatter as templates), adds `<meta name="description">`, and rewrites nav/product anchors. Rendered HTML is the QA/publish input; the QA/publish suites and browser E2E pass on this revision, so no regression to the audit/repair/publish gate was observed. Currency agreement is re-checked in Phase 2.
- **SID-10 validation (`packages/common_utils/validators.py`, commit `6c10e77`)**: `safe_child` now rejects absolute/drive paths using `PureWindowsPath` on every host. This tightens `I-S3`; `tests/security` passes.
- **Revised Flutter client (`voicefront/lib/services/voicefront_backend_service.dart`)**: validates `version_id` (`^[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}$`), binds QA to the rendered version, and requires the publish `live_url` path to equal `/storefronts/$version/index.html`. This matches the publish contract and cannot accept a stale/mismatched version. Static review only (Flutter absent).
- **DHI-06..DHI-12 and AAY-03..AAY-12** are recorded complete on the merged tracker at `5dbcf96`; the QA/repair/publish-facing slices above were re-verified by the suites in this evidence.

## Blockers

- `B-003`: managed Playwright Chromium mismatch; system Chrome channel is the documented workaround.
- `B-006`: live S3/CloudFront smoke requires human-approved credentials and infrastructure.
- `B-014`: Docker daemon unavailable; Compose runtime not smoke-tested.
- `B-016`: Terraform and AWS CLIs unavailable.
- Flutter SDK absent on this host; client runtime/analyzer not re-run here.

## Next Eligible Task

Phase 1 (Baseline and proof integrity): check browser and container prerequisites independently, review STAB-01/STAB-02, and rerun the publish-service regression.
