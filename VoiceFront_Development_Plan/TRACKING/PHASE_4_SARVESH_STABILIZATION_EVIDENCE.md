# Phase 4 - Sarvesh - Flutter Reliability and Usability Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `75c0f5b` (contains `5dbcf96`; `main` untouched)
- **Phase:** 4 - Flutter reliability and usability
- **Assignment:** Verify QA reports against the intended version after repair; review STAB-12..STAB-16 from the QA/repair/publishing perspective; run `services/publish-service/tests` regression.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider` | `39 passed in 0.83s`; exit `0` | PASS |
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.64s`; exit `0` | PASS |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q -p no:cacheprovider` | `2 passed in 46.82s`; exit `0` | PASS (Chrome-channel workaround, `B-003`) |

## QA Reports vs Intended Version After Repair

- `services/qa-service/routers/qa.py:121-122` stores the repaired candidate as a **new** version and returns it in the `X-Storefront-Version` response header (`VERSION_HEADER`); the original bundle is never overwritten (`tests/e2e/test_versioned_publish.py:137-148` asserts the original fixture bytes are unchanged and the repaired header differs).
- `run_qa` re-audits the candidate and stores it only when the fresh audit confirms the repair; if the re-audit finds a new finding, `repaired_count == 0`, no version header is set, no bundle is stored and a manual note is recorded (`test_run_qa_rejects_repair_when_reaudit_finds_new_finding`).
- The browser E2E confirms both the deterministic and the SQLite-reused repair paths produce a new version and preserve the original.
- **Finding P4-1 (STAB-14, owner Dhiren)**: `QaReportOut` (`services/qa-service/routers/qa.py:30-55`) has no `version_id` field; the repaired version association is carried only by the `X-Storefront-Version` header. The Flutter client binds it (`voicefront/lib/services/voicefront_backend_service.dart:326-338`) and rejects mismatched IDs, but the report body alone cannot identify its version.
- The Flutter client itself could not be executed here (Flutter SDK absent on this host); STAB-12..STAB-16 UI checks were not run.

## Review of STAB-12..STAB-16 (QA / repair / publishing perspective)

- **STAB-12** (draft create/edit/save): not executable here (Flutter absent); no QA/publish-layer defect observed.
- **STAB-13** (disposable workspaces / malformed JSON): not executable here.
- **STAB-14** (version association): backend association verified (header + new version); see finding P4-1 for the report body.
- **STAB-15** (connection loss, stale replies, retry): server-side QA/publish failure paths verified in `tests/e2e/test_failure_propagation.py` (Phase 0); client behavior not executed.
- **STAB-16** (accessibility/locale UI): not executable here.

## Blockers

- Flutter SDK and Android device/emulator absent on this host; `B-003`, `B-006`, `B-014`, `B-016` remain.

## Next Eligible Task

Phase 5 (Rendering and verified repair): owned checks STAB-19 (audit the 19 active QA rules) and STAB-21 (SQLite patch reuse), which require STAB-18/STAB-20 evidence from Dhiren.
