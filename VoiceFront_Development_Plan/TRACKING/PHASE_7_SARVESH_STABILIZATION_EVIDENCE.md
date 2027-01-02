# Phase 7 - Sarvesh - Journeys, Reliability and Usability Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `04454fc` (contains `5dbcf96`; `main` untouched)
- **Phase:** 7 - Journeys, reliability and usability
- **Assignment:** STAB-29 (repeated/concurrent workflow observations) depends on STAB-27/STAB-28 (Siddhesh), whose evidence is not present in this tree. Independent repeat-run measurements are recorded below; no capacity claim is made.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.63s`; exit `0` | PASS |
| Repeated browser QA audit on `fixture-bad` x3 (one process) | `65` findings each run; `1782`, `1687`, `1719` ms | Measured |
| Chrome process count before / after | `12` / `12` | No leak observed |
| Versioned publish E2E run 1 (`--basetemp .tmp/phase7-run1`) | `2 passed in 51.44s`; temp bytes `137143` | PASS |
| Versioned publish E2E run 2 (`--basetemp .tmp/phase7-run2`) | `2 passed in 45.96s`; temp bytes `137141` | PASS (no growth) |
| SQLite contention (`BEGIN EXCLUSIVE`, Phase 5) | recall returned `set()` after `7485 ms` (5 s sqlite timeout) | Graceful, measurable stall |

## STAB-29 Observations

To repeat the sequential browser check, use the [Phase 5 audit](PHASE_5_SARVESH_STABILIZATION_EVIDENCE.md) three times in one process on `fixture-bad.html`. Record findings and process counts before and after. With `RUN_BROWSER_PIPELINE=1` and `QA_CHROMIUM_CHANNEL=chrome`, run `python -m pytest tests/e2e/test_versioned_publish.py -q --basetemp <fresh-directory>` twice with different empty temporary paths. Sum each directory’s file sizes after its run. The sample excludes concurrent workflows.

- **Browser cleanup:** repeated audits and two full E2E processes left the Chrome process count unchanged (`12` -> `12`).
- **Temp storage:** two independent E2E basetemps were effectively identical (`137143` vs `137141` bytes); no growth between runs.
- **Version isolation:** `tests/e2e/test_versioned_publish.py` asserts the original bundle bytes are unchanged after repair and that the repaired revision is a new version.
- **Duplicate operations:** two publishes of the same version returned `200` with the same URL (Phase 6); same deterministic `CallerReference`.
- **Restart recovery:** SQLite history/patch store persisted across a fresh import (Phase 5); the E2E runs in fresh service processes each time.
- **SQLite contention:** an exclusive lock stalls recall for ~7.5 s before failing safe; no data loss observed.
- **Capacity:** NOT inferred. Only sequential repeats were run; no concurrent load or capacity limit was measured, and none is claimed.

## Review of STAB-26..STAB-30 (QA / repair / publishing perspective)

- **STAB-26** (15 seed journeys x 2 input modes): no 30-combination journey evidence is present in this tree.
- **STAB-27** (service failure replay): `tests/e2e/test_failure_propagation.py` passes `8` tests (Phase 6); a full journey replay record is not present.
- **STAB-28** (timing breakdown): no recorded startup/ASR/NLP/render/QA/repair/publish timing table is present; only the per-check timings in this file and Phases 5-6.
- **STAB-29**: independent repeat-run observations above; STAB-27/STAB-28 dependency still open.
- **STAB-30** (10-15 consenting users): not started; no study data.

## Blockers

- STAB-27/STAB-28 evidence absent; `B-003`, `B-006`, `B-014`, `B-016` remain.

## Handoff

Siddhesh owns STAB-27 and STAB-28. Sarvesh needs those results and an approved isolated host before the [STAB-29 concurrency exercise](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-7). The two sequential runs leave capacity unresolved.
