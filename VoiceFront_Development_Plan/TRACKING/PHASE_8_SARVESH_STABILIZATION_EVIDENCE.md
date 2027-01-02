# Phase 8 - Sarvesh - Freeze and Acceptance Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `88a74d6` (contains `5dbcf96`; `main` untouched)
- **Phase:** 8 - Freeze and acceptance
- **Assignment:** Review STAB-31..STAB-33, verify the published artifact and prepare recovery instructions.

## Registered Proofs on the Single Candidate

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

- **F-4 (STAB-02, owner Siddhesh):** `scripts/verify_step.py` runs commands with bare `python`, which on this host resolves to `C:\Users\dhanr\AppData\Roaming\uv\python\...\python.exe` (no pytest). Proofs S3, S4, N5 and SID-10-COMPOSE therefore report `RED` although they pass under `.venv\Scripts\python.exe`. The verifier should invoke `sys.executable` or the project venv.
- **A4 is genuinely red:** `scripts/check_invariants.py --rule no-syspath` reports `51 hits (allowed 0)` across `scripts/`, `tests/` and `services/*/conftest.py` (e.g. `services/qa-service/conftest.py:7-9`, `tests/e2e/_loader.py:46-47`). This is a real open proof on the candidate.
- I2 and F1 cannot run on this host (no `terraform`, no `flutter`); `verify_step.py` crashes with `FileNotFoundError` instead of SKIP (F-1, Phase 1).
- G0 was not run because `scripts/record_baseline.py` rewrites tracked `tests/baseline.json`.

## Published Artifact Verification

- S3 key is `storefronts/{version_id}/index.html` (`services/publish-service/core/s3_uploader.py:_storefront_key`, `test_storefront_key_is_scoped_to_public_prefix`); live URL path is `/storefronts/{version_id}/index.html`.
- The browser E2E asserts the uploaded file bytes equal the audited HTML (`uploaded.read_bytes() == html.encode("utf-8")`), the live URL ends with `/storefronts/{version}/index.html`, and a failed-QA version returns `409` with no uploaded file.
- Repair produces a new version and leaves the original bundle bytes unchanged; publishing the repaired version uploads exactly the re-audited bytes.
- Success is returned only after CloudFront invalidation is confirmed (`test_publish_storefront_returns_live_url_only_after_invalidation_confirmed`).

## Recovery Instructions (offline / stubbed-AWS scope)

1. **QA failed (409 `PUBLISH_QA_NOT_PASSED`):** run `/v1/qa/run` with `auto_repair: true`; if a repaired version is returned in `X-Storefront-Version`, review and publish that new version. The original bundle is preserved.
2. **QA unavailable (502 `PUBLISH_QA_UNAVAILABLE`):** check the QA service `/health`; do not publish until a valid QA report is returned.
3. **Missing bundle (404 `PUBLISH_BUNDLE_NOT_FOUND`):** regenerate the layout for the version; the bundle directory is the source of truth (`LAYOUT_BUNDLE_DIR` / `QA_REPAIRED_BUNDLE_DIR`).
4. **Missing config (503 `PUBLISH_NOT_CONFIGURED`):** set `PUBLISH_DOMAIN`, `PUBLISH_S3_BUCKET`, `PUBLISH_CLOUDFRONT_DIST_ID`, `PUBLISH_AWS_REGION`; no upload occurs before validation.
5. **Invalidation timeout (502):** the S3 object is already written; republish the same version (deterministic `CallerReference`) and wait for confirmation. Do not report success before invalidation completes.
6. **Rollback:** republish a previously audited immutable version id (old bundles are never overwritten), then confirm invalidation. Restore `qa_history.db` and the generated/repaired bundle directories from backup to recover the QA/patch store.
7. **Live staging:** still requires human action (`B-006`, `B-016`); no agent cloud mutation.

## STAB-31..STAB-33 Review

- **STAB-31** (defect triage / freeze): candidate is frozen at `88a74d6` for this evidence; open P0 extraction defects (BUG-001/002/003), A4 red proof and verifier findings (F-1..F-4) remain to triage.
- **STAB-32** (repeat checks on one commit): recorded above; separate PASS / verifier-RED / blocked / unavailable outcomes.
- **STAB-33** (documentation, sign-off, handoff): not assembled; STAB-26..30 evidence is not present in this tree.

## Blockers

- STAB-26..30 evidence absent; A4 red; F-1..F-4 verifier defects; `B-003`, `B-006`, `B-014`, `B-016` remain.

## Next Eligible Task

Phase 9 (Pattern library): CMP-05 requires CMP-04 and INT-02 requires INT-01/CMP-02, none of which are present; record blocked status and any independent review.
