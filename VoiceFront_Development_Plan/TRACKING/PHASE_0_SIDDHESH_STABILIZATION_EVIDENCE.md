# Phase 0 - Siddhesh - Carry-forward Integration Evidence

- **Date:** 2027-01-02
- **Owner:** Siddhesh
- **Branch:** `main` (sole authoritative branch)
- **Starting revision:** `ac1606b8e4908498d3910734de6d9ba2e98fb28e`
- **Phase:** 0 - Carry-forward
- **Assignment:** Recheck the voice handoff and SID-09 through SID-12 after dependent client changes; review AAY-03..AAY-12 and DHI-06..DHI-12 from integration/release; run `tests/contract`; record open limits.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest tests/contract -q` (workspace temp) | `93 passed in 20.46s`; exit `0` | PASS |
| `python -m pytest tests/e2e tests/security -q` (workspace temp) | `110 passed, 5 skipped in 25.28s`; exit `0` | PASS; skips are opt-in browser/Docker checks |
| `python scripts/run_all_suites.py` | layout 49, security 96 pass + 1 skip, e2e 14 pass + 4 skip, contract 93, nlp 37, layout-service 11, qa 39, publish 35; ASR initially failed one optional-SDK timeout case, fixed and rerun `36 passed` | PASS after fixes |
| `python scripts/verify_step.py SID-09-FACTS` | `37 passed in 1.63s`; exit `0` | PASS |
| `python scripts/verify_step.py SID-09-LATENCY` | `9 passed in 0.82s`; exit `0` | PASS |
| `python scripts/verify_step.py SID-10-PROOFS` | `12 passed in 1.27s`; exit `0` | PASS |
| `python scripts/verify_step.py SID-10-FLUTTER` | `16 passed in 1.15s`; exit `0` | PASS |
| `python scripts/verify_step.py SID-10-COMPOSE` | `7 passed, 7 deselected in 2.22s`; exit `0` | PASS |
| `python scripts/measure_voice_latency.py --repetitions 1 --output .tmp/voice-latency-phase0.json` | exit `0`; timeout audit `PASS`; live path `BLOCKED` (B-005) | PASS offline; live blocked |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` | PASS |
| `python scripts/check_invariants.py --rule I-A5` | `PASS no direct Groq access (0 hits, allowed 0)` | PASS |

## Fixes Made During Recheck

- `2f664fb` (`services/nlp-service/core/schema_builder.py`): live-path exception imports from the optional `groq` SDK now fall back to local exception classes, so offline fake-client tests exercise retries/timeouts instead of raising `ModuleNotFoundError`.
- `fc4887b` (`services/asr-service/core/whisper_engine.py`): same fail-closed handling for the ASR live path; injected `_live_call` timeout tests now reach the timeout branch. Real SDK calls remain unchanged.

## Measured Timeout Audit (AAY-10)

- ASR: upstream call 25 s, server 45 s, Flutter client 50 s.
- NLP: server 25 s, Flutter client 30 s.
- `scripts/measure_voice_latency.py` timeout audit `status=PASS`; live network/audio measurement remains `BLOCKED` under B-005/B-017.

## Review Findings / Open Items

- AAY-03..AAY-12 and DHI-06..DHI-12 remain recorded complete on the merged tracker; the extraction and voice fixes above are regression evidence on the integrated candidate.
- B-003 (managed Chromium mismatch; system Chrome workaround), B-005/B-017 (licensed audio/live key), B-006 (live AWS), B-014 (Docker daemon), B-015 (ingress/rate-limit decision), B-016 (Terraform/AWS CLIs), B-018 (Android device) remain open external/decision limits.
- `flutter --version` did not complete within the bounded probe on this host; Flutter runtime evidence remains a separate host-dependent check.
- The offline timeout audit and service suites do not establish live speech quality, WER or live latency.

## Handoff to Phase 1

Run `python -m pytest tests/contract -q` from the repository root as the regression check. Carry forward the open blockers above and keep live/browser/device claims separate from the offline pass.