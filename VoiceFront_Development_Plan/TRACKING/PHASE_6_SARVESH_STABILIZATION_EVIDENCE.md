# Phase 6 - Sarvesh - Publishing and Deployment Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `68a36bb` (contains `5dbcf96`; `main` untouched)
- **Phase:** 6 - Publishing and deployment
- **Assignment:** STAB-22 (container build/run), STAB-23 (publish failure paths and exact bytes), STAB-24 (human staging). STAB-22 is blocked by `B-014`; STAB-24 by `B-006` and `B-016`.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.75s`; exit `0` | PASS |
| `python -m pytest tests/e2e/test_failure_propagation.py -q -p no:cacheprovider` | `8 passed, 1 warning in 1.65s`; exit `0` | PASS |
| `python -m pytest tests/security/test_container_hardening.py -q -p no:cacheprovider -rs` | `13 passed, 1 skipped in 1.36s`; exit `0` | PASS; skip is `B-014` Docker daemon |
| `docker-compose -f infra/docker/docker-compose.dev.yml config --quiet` | exit `0` | PASS (configuration only) |
| `docker info` | exit `1` (no daemon) | BLOCKED (`B-014`) |
| `terraform` / `aws` CLIs | absent | BLOCKED (`B-016`) |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q -p no:cacheprovider` | `2 passed` (Phase 4 run on same candidate) | PASS (stubbed AWS) |

## STAB-23 - Publish Failure Paths and Exact Bytes

| Check | Measured evidence | Result |
|---|---|---|
| Passing QA uploads exact audited bytes | `test_upload_bundle_preserves_exact_audited_bytes`; browser E2E asserts `uploaded.read_bytes() == html.encode("utf-8")` | PASS |
| Failing QA blocked, no upload | `test_publish_never_uploads_when_qa_fails_or_is_unavailable` (409, uploader not called); browser E2E `fixture-bad` -> 409, no upload file | PASS |
| Unavailable QA blocked | unit test (`QA_URL` unreachable -> 502, no upload); browser E2E -> 502, no upload file | PASS |
| Malformed QA report rejected | `test_publish_rejects_malformed_qa_report` -> 502 | PASS |
| Missing bundle | router check: `404 PUBLISH_BUNDLE_NOT_FOUND` | PASS |
| Invalid version id | router check: `400 PUBLISH_INVALID_REQUEST` | PASS |
| Absent configuration | `test_publish_rejects_missing_or_invalid_configuration_before_upload` -> 503 before upload | PASS |
| Operator authorization | router check without `X-API-Key` -> `401`; `tests/e2e/test_failure_propagation.py` auth/rate-limit gates | PASS |
| Failed upload | `test_upload_bundle_raises_publish_error_on_client_error` -> `PUBLISH_S3_FAILED` | PASS |
| Invalidation timeout fails closed | `test_publish_storefront_fails_closed_if_invalidation_never_completes` -> 502, no live URL | PASS |
| Success only after confirmed invalidation | `test_publish_storefront_returns_live_url_only_after_invalidation_confirmed`; `...orders_upload_invalidation_and_poll` | PASS |
| Repeat operation | router check: two publishes of `v1` both `200` with the same URL; uploader called twice (same key overwritten); `CallerReference` is deterministic (`publish-<sha256(paths)>`) | PASS (idempotent same-version republish) |
| Repaired revision selection | browser E2E: deterministic and reused repair produce a new version; only the repaired version is published | PASS |

## STAB-22 - Container Runtime (BLOCKED)

- `docker info` exits `1`: no Docker daemon (`B-014`), so the five-image build/start, fixed-port health, non-root runtime, shared volumes, SQLite persistence and restart checks could not be run.
- Static checks pass: `tests/security/test_container_hardening.py` `13 passed`; `docker-compose config --quiet` exit `0`.

## STAB-24 - Human Staging (BLOCKED)

- `B-006` (human-approved AWS credentials/infrastructure) and `B-016` (Terraform/AWS CLIs absent) block Terraform `fmt`/`validate`/`plan`, staging publication, retrieval and rollback. No cloud mutation was attempted.

## Blockers

- `B-014` (Docker daemon), `B-006` (live AWS), `B-016` (Terraform/AWS CLI), `B-003` (browser channel) remain.

## Next Eligible Task

Phase 7 (Journeys, reliability and usability): STAB-29 repeated/concurrent workflow observations, which depends on STAB-27/STAB-28 (not present).
