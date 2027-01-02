# Phase 8 - Sarvesh - Freeze and Acceptance Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `88a74d6` (contains `5dbcf96`; `main` untouched)
- **Phase:** 8 - Freeze and acceptance
- **Assignment:** Review STAB-31..STAB-33, verify the published artifact and prepare recovery instructions.

## Registered Proofs on the Single Candidate

These are Sarvesh’s results on `88a74d6`. Siddhesh checked the recovery steps after [PR #6](https://github.com/sid17905/VoiceFront-Store/pull/6) merged into `main` at `edbddf2`. The [shared Phase 8 decision](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-8) is still pending.

Non-browser steps run through `scripts/verify_step.py`:

| Step | Result | Classification |
|---|---|---|
| `G2` | `GREEN` after removing session temp dirs | PASS |
| `S1, S2, S5, S6, S7, S8, S9, A1, A2, A3, Q1, L4, T7` | `0` (GREEN) | PASS |
| `S3, S4, N5, SID-10-COMPOSE` | verifier `RED` (exit 1) | Verifier interpreter mismatch (F-4); pass direct below |
| `A4` | verifier `RED`; direct `FAIL no sys.path hacks - 51 hits (allowed 0)` | **Genuine FAIL** |

Direct reruns with `.venv\Scripts\python.exe`:

| Proof | Direct result |
|---|---|
| S3 `tests/security/test_validators.py` | `32 passed`; exit `0` |
| S4 `tests/security/test_scrape_guard.py` | `17 passed`; exit `0` |
| N5 `services/nlp-service/tests/integration/test_schema_f1.py -s` | `7 passed`; `schema validity 0.900`, `price agreement 1.000`; exit `0` |
| SID-10-COMPOSE `test_container_hardening.py -k compose` | `7 passed, 7 deselected`; exit `0` |
| L6 `test_localized_template_matrix` (Chrome) | `1 passed in 24.43s`; exit `0` |
| P1/Q3/Q4 `test_versioned_storefront_publish_and_repair` (Chrome) | `1 passed in 22.04s`; exit `0` |

### Phase 8 Findings

- **F-4** · On Sarvesh’s host, bare `python` launched a different environment without pytest. Direct runs under the project interpreter succeeded. See [the Phase 1 recheck](PHASE_1_SARVESH_STABILIZATION_EVIDENCE.md) for Siddhesh’s later verifier results at `c1e79cb`.
- **A4 is genuinely red:** `scripts/check_invariants.py --rule no-syspath` reports `51 hits (allowed 0)` across `scripts/`, `tests/` and `services/*/conftest.py` (e.g. `services/qa-service/conftest.py:7-9`, `tests/e2e/_loader.py:46-47`). This is a real open proof on the candidate.
- I2 and F1 cannot run on this host (no `terraform`, no `flutter`); `verify_step.py` crashes with `FileNotFoundError` instead of SKIP (F-1, Phase 1).
- G0 was not run because `scripts/record_baseline.py` rewrites tracked `tests/baseline.json`.

## Published Artifact Verification

- S3 key is `storefronts/{version_id}/index.html` (`services/publish-service/core/s3_uploader.py:_storefront_key`, `test_storefront_key_is_scoped_to_public_prefix`); live URL path is `/storefronts/{version_id}/index.html`.
- The browser E2E asserts the uploaded file bytes equal the audited HTML (`uploaded.read_bytes() == html.encode("utf-8")`), the live URL ends with `/storefronts/{version}/index.html`, and a failed-QA version returns `409` with no uploaded file.
- Repair produces a new version and leaves the original bundle bytes unchanged; publishing the repaired version uploads exactly the re-audited bytes.
- Success is returned only after CloudFront invalidation is confirmed (`test_publish_storefront_returns_live_url_only_after_invalidation_confirmed`).

## Recovery instructions for offline and stubbed publication

1. **QA failed (409)** · Keep publication disabled. For a stored version, request `POST /v1/qa/run` with `auto_repair` enabled. Preserve the original. If a repair returns `X-Storefront-Version`, review the new HTML and its fresh report together. Require `qa_report.passed == true` for that ID before attempting publication. A remaining critical finding blocks publication even after a repair. The [publisher](../../services/publish-service/routers/publish.py) audits the stored bytes again.
2. **QA unavailable** · Check `QA_URL` and QA health. Missing configuration returns 503. A failed request or invalid report returns 502. Keep publication blocked until QA returns a valid passing report.
3. **Missing bundle (404)** · Restore the original bytes from a trusted backup if available. Regeneration creates a [new version ID](../../packages/common_utils/bundles.py). Run QA and obtain merchant review of that version before publication.
4. **Missing publish configuration (503)** · Ask the operator to verify `PUBLISH_DOMAIN`, `PUBLISH_S3_BUCKET`, `PUBLISH_CLOUDFRONT_DIST_ID` and `PUBLISH_AWS_REGION`. The publisher validates configuration before upload.
5. **Invalidation timeout (502)** · The upload already occurred. Review the operation before retrying the same immutable version. Confirm invalidation and retrieval of the audited bytes before reporting live success.
6. **Rollback** · Under D-02 each version has [its own URL](../../services/publish-service/core/s3_uploader.py). Verify the previous revision, then restore its link through the approved operator process. Republishing an old ID leaves the newer URL unchanged. Restore bundle directories and the SQLite database from backup if needed.
7. **Live staging** · Human approval and the B-006 and B-016 prerequisites remain outstanding.

**Integration recheck at `edbddf2`** · With temporary generated and repaired directories and an isolated `QA_HISTORY_PATH`, store the same HTML twice with `store_bundle`. Use one image without alt text. Call [`run_qa`](../../services/qa-service/routers/qa.py) on the first ID with automatic repair. Mock the detector to return critical alt-text and contrast findings at 320 px, then only critical contrast. The two starting IDs differed. The repaired ID was distinct, the original bytes remained intact, and the report showed one repair, one critical finding, `FAILED` and `passed=False`. No upload was attempted. The first Windows cleanup encountered an open SQLite handle. A repeat with garbage collection before cleanup exited 0.

## STAB-31..STAB-33 Review

- **STAB-31** · `88a74d6` identifies the measurements above. A release freeze still requires the owner evidence and disposition of BUG-001 and BUG-003 (P0), BUG-002 (P1) and the failed A4 check.
- **STAB-32** (repeat checks on one commit): recorded above; separate PASS / verifier-RED / blocked / unavailable outcomes.
- **STAB-33** (documentation, sign-off, handoff): not assembled; STAB-26..30 evidence is not present in this tree.

## Blockers

- STAB-26 through STAB-30 evidence is incomplete. A4 failed on the reviewed revision. B-003, B-006, B-014 and B-016 limit the environments covered.

## Handoff

Siddhesh will collect the missing journey, reliability and usability evidence before the shared freeze. [Phase 9](PHASE_9_SARVESH_STABILIZATION_EVIDENCE.md) contains independent preparation only.
