# Phase 1 - Sarvesh - Baseline and Proof Integrity Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `fbc8091` (tree clean; `main` untouched)
- **Phase:** 1 - Baseline and proof integrity
- **Assignment:** Check browser and container prerequisites independently; review STAB-01/STAB-02 from the QA/repair/publishing perspective; run `services/publish-service/tests` regression.

## Measured Environment (STAB-01 review input)

| Item | Measured value |
|---|---|
| OS | `Windows-11-10.0.26300-SP0` |
| Python | `3.12.13` |
| pytest | `8.3.3` |
| Node | `v24.14.0` |
| Browser | system Google Chrome `159.0.8154.113` (`QA_CHROMIUM_CHANNEL=chrome`) |
| Docker | `docker info` exit `1` (no daemon, `B-014`); `docker-compose ... config --quiet` exit `0` |
| Terraform | absent (`B-016`) |
| AWS CLI | absent (`B-016`) |
| Flutter / Dart | absent on this host |
| Manifests present | `requirements-dev.txt`, `pytest.ini`, `package.json`, `voicefront/pubspec.yaml` |

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.65s`; exit `0` | PASS |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift`; exit `0` (Phase 0) | PASS |
| `python scripts/verify_step.py --list` | lists `G0, G2, S1-S9, A1-A4, Q1, Q3, Q4, L4, I2, F1, T7, P1, L6, N5, SID-10-COMPOSE`; exit `0` | PASS |

## STAB-01 Review (QA / repair / publishing perspective)

- Candidate revision `fbc8091` has a clean working tree; `docs/state.json` and `tests/baseline.json` status verified (`tests/baseline.json` tracked, unchanged).
- `schema-drift` invariant passes: generated schemas match Pydantic on this candidate.
- Unavailable dependencies are recorded rather than assumed: Docker daemon (`B-014`), Terraform/AWS CLIs (`B-016`), Flutter/Dart (this host), managed Playwright Chromium (`B-003`, system Chrome workaround).

## STAB-02 review on `fbc8091`

- **Child-exit gate works:** controlled failing example `python -c "import sys; sys.exit(3)"` through `verify_step.verify()` printed `RED (exit 3)` and returned `1`; the passing example returned `0`. The release gate catches a non-zero child exit.
- **Finding F-1 (skip probe crash):** `scripts/verify_step.py:45` (`run`) does not catch `FileNotFoundError`. With `terraform` absent, `python scripts/verify_step.py I2` raised `FileNotFoundError: [WinError 2]` and exited `1` instead of reporting `SKIP`/`UNAVAILABLE`. The same applies to `F1` (`flutter --version`) when Flutter is absent. Owner: Siddhesh (STAB-02).
- **Finding F-2 (SKIP counted as green in summary):** `verify()` returns `0` for SKIP (`scripts/verify_step.py:56-61`) and `--all` summarizes any `0` as `"green"` (`scripts/verify_step.py:104`), so a skipped step is reported green in the summary dict even though the line prints `SKIP`. PASS and SKIPPED are not distinguished in the summary. Owner: Siddhesh (STAB-02).
- **Finding F-3 (G0 cannot fail):** `scripts/record_baseline.py:main()` returns `0` unconditionally after writing `tests/baseline.json`; suite failures are recorded as `fail` status but do not make G0 exit non-zero. G0 is a recorder, not a gate; the release decision must not treat G0's exit `0` as suite pass. Owner: Siddhesh (STAB-02).

## Blockers

- `B-003`, `B-006`, `B-014`, `B-016` remain as recorded; Flutter SDK absent on this host.

## Integration recheck by Siddhesh

On `c1e79cb`, run `python scripts/verify_step.py SID-10-PROOFS`. All 12 cases passed, including [F-4 from the Phase 8 review](PHASE_8_SARVESH_STABILIZATION_EVIDENCE.md#phase-8-findings). Optional launchers now record a skip, required launchers fail, and the summary keeps skips distinct. Python probes and commands run under the active interpreter. The existing CLI exit policy for skips is unchanged.

To check G0 independently, point `record_baseline.ROOT`, `OUT` and `SUITES` at a temporary directory, a JSON output file there and one temporary pytest module containing `assert 3 == 3499`. Run `record_baseline.main()` as a child of the verifier and pass its exit code through. The suite failed with exit 1, the JSON retained that result and the verifier returned 1 with a red status. On a separate clean export of the actual candidate, `python scripts/verify_step.py G0` returned 0. All nine child exits were 0, with 381 passes and 5 skips. Three opt-in browser checks passed separately. Lighthouse and local Docker runtime evidence remained unavailable.

[STAB-01 and STAB-02](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-1) still require an accepted handoff and review for the claimed environment.
