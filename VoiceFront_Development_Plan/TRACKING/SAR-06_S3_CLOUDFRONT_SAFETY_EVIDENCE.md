# SAR-06 — Repair-Learning Scope and S3/CloudFront Safety Evidence

- **Date:** 2026-12-29
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-06` — Repair-learning scope decision and S3/CloudFront safety verification

## Learning-Scope Decision

- The implemented repair-learning mechanism is SQLite verified-patch reuse:
  - `services/qa-service/core/history.py` owns `rule_failures`, `fix_store` and `verified_patches` writes.
  - `services/qa-service/core/learn_engine.py` records only confirmed repairs and recalls only supported/requested fixes.
  - `services/qa-service/routers/qa.py` re-audits candidate repairs before calling `learn_patch()`.
- FAISS/CodeBERT is **deferred unless the project scope explicitly changes**. The repository has no FAISS/CodeBERT dependency or index, and `docs/INVARIANTS.md` I-A7 prohibits adding heavy learning dependencies without a recorded decision.
- The implemented mechanism is deterministic patch reuse, not model fine-tuning or vector similarity search.

## S3/CloudFront Safety Verification

- `services/publish-service/core/s3_uploader.py`
  - `_storefront_key()` calls `safe_version_id()` before constructing any key, rejecting traversal, separators, percent-encoding and overlong IDs.
  - `upload_bundle()` writes only under `STOREFRONT_PREFIX` (`storefronts/`) and sets no object ACL.
  - `verify_prefix_isolation()` fails closed when no policy exists, when public read is bucket-wide or outside `storefronts/`, and ignores private statements. A prefix-scoped public read is required for `True`.
  - `publish_storefront()` validates a supplied domain hostname before upload; invalid hostnames fail with `503 PUBLISH_NOT_CONFIGURED` without calling S3.
  - The publish order is upload → create invalidation → poll invalidation → return live URL.
  - Polling client errors raise `PUBLISH_S3_FAILED` with status `502`; a poll timeout returns `False` and `publish_storefront()` raises `PUBLISH_S3_FAILED` with status `502` instead of reporting a live URL.
  - The live URL is derived from the uploaded key and the validated domain, preventing key/URL disagreement.

## Focused Tests

| Test | Coverage |
|---|---|
| `test_storefront_key_is_scoped_to_public_prefix` | Keys stay under `storefronts/`. |
| `test_publish_storefront_orders_upload_invalidation_and_poll` | Upload → invalidation → poll ordering and matching invalidation path. |
| `test_publish_storefront_fails_closed_if_invalidation_never_completes` | Timeout returns `PUBLISH_S3_FAILED`/`502`, never a live URL. |
| `test_publish_storefront_rejects_invalid_live_host` | Hostname validation fails closed before S3. |
| `test_wait_for_invalidation_wraps_cloudfront_client_error` | CloudFront polling errors are wrapped as `PUBLISH_S3_FAILED`/`502`. |
| `test_prefix_scoped_put_grant_does_not_make_read_public` | Public write-only grants do not create public read access. |
| `test_storefront_key_rejects_unsafe_version_ids` | Traversal/unsafe version IDs are rejected. |
| `test_missing_policy_is_false`, `test_bucket_wide_read_is_false`, `test_whole_bucket_arn_is_false`, `test_public_read_outside_prefix_is_false` | Broad or missing bucket policies fail closed. |

## Commands and Results

| Command | Result |
|---|---|
| `python -m pytest tests -q` from `services/publish-service` | `35 passed` |
| `python -m pytest tests -q` from `services/qa-service` | `39 passed` |
| `python -m pytest tests/security/test_validators.py -q` from repository root | `28 passed` |
| `ruff check --select E9,F63,F7,F82` on changed publish Python files | `All checks passed!` |
| `git diff --check` | Passed |

## Remaining / Handoff

- No live AWS calls were made; all S3/CloudFront behavior is verified with stubs and unit tests per `D-05` and offline-test policy.
- No bucket policy or Terraform resource was changed.
- The next Sarvesh task remains `SAR-07` (browser QA report and controlled publish smoke evidence) on 2026-12-31.
