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
- The [Flutter client](../../voicefront/lib/services/voicefront_backend_service.dart) submits the requested version for QA, checks repair metadata and requires the returned publication URL to identify that version. This was a static review. Stale responses and device behavior need separate checks.
- **DHI-06..DHI-12 and AAY-03..AAY-12** are recorded complete on the merged tracker at `5dbcf96`; the QA/repair/publish-facing slices above were re-verified by the suites in this evidence.

## Blockers

- `B-003`: managed Playwright Chromium mismatch; system Chrome channel is the documented workaround.
- `B-006`: live S3/CloudFront smoke requires human-approved credentials and infrastructure.
- `B-014`: Docker daemon unavailable; Compose runtime not smoke-tested.
- `B-016`: Terraform and AWS CLIs unavailable.
- Flutter SDK absent on this host; client runtime/analyzer not re-run here.

## Integration handoff to Siddhesh

At `edbddf2`, the merge of [PR #6](https://github.com/sid17905/VoiceFront-Store/pull/6), the [nine CI jobs](https://github.com/sid17905/VoiceFront-Store/actions/runs/53262517370) passed. In separate offline runs on Windows with Python 3.14.3, `python -m pytest <path> -q` exited 0 for `services/publish-service/tests` (35 passed), `services/qa-service/tests` (39 passed with one cache-directory warning), `tests/contract` (84 passed) and `tests/e2e/test_failure_propagation.py` (8 passed).

The [phase board](../../docs/v2/2027-01-01/TRACKING/PROGRESS_TRACKER.md#phase-0-handoff) separates completed original assignments from open release evidence. Recheck merchant facts and the voice timeout audit before sign-off. Later reports provide independent observations while dependencies remain open.
