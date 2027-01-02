# Phase 3 - Sarvesh - Speech and Localization Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `09a37e4` (contains `5dbcf96`; `main` untouched)
- **Phase:** 3 - Speech and localization
- **Assignment:** Review service availability and the missing-provider response; review STAB-08..STAB-11 from the QA/repair/publishing perspective; run `services/publish-service/tests` regression.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/asr-service/tests -q -p no:cacheprovider` | `36 passed, 1 warning in 0.78s`; exit `0` | PASS |
| `python -m pytest services/asr-service/tests/test_asr_modes.py -q -p no:cacheprovider -rs` | `34 passed, 1 warning in 0.80s`; exit `0` | PASS |
| `python -m pytest services/nlp-service/tests -q -p no:cacheprovider` | `17 passed, 1 warning in 0.87s`; exit `0` | PASS |
| `python -m pytest services/nlp-service/tests/integration/test_multilingual_fallback.py -q -p no:cacheprovider` | `2 passed in 0.42s`; exit `0` | PASS |
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.63s`; exit `0` | PASS |

## Service Availability and Missing-Provider Behavior

- **ASR (`services/asr-service/core/whisper_engine.py`, `routers/transcribe.py`)**: live mode with no provider key raises `AsrUnavailable` and returns HTTP `503` with `error_code = ASR_UPSTREAM_UNAVAILABLE`; it does not fabricate a transcript (`test_live_mode_without_key_is_503`). Missing `tenacity` also returns `503`. Simulator mode is explicit: response `mode = "simulator"` plus a synthetic-transcript warning (`test_simulator_mode_is_explicit`, `test_simulator_warning_and_explicit_mode_are_present`).
- **NLP (`services/nlp-service/core/schema_builder.py`)**: a missing provider (`GroqNotConfigured`) returns the labelled fallback (`spec.source = "fallback"`) with structured `invalid_fields`; a timeout falls back with a labelled reason (`test_explicit_timeout_falls_back_with_labelled_reason`).
- **No Sarvam AI / AgentRouter integration exists in code** (`git grep -i -E 'sarvam|agentrouter'` returned no matches outside docs). The provider migration described for STAB-08..11 is not started.

## Review of STAB-08..STAB-11 (QA / repair / publishing perspective)

- **STAB-08** (consented recordings, 20/locale): no consented recording manifest/clips are present; live evidence is unavailable (`B-005`).
- **STAB-09** (WER measurement): not computed; requires STAB-08 clips and live provider.
- **STAB-10** (Android device permission/denial/recovery): Flutter SDK and an Android device/emulator are absent on this host; not verified here.
- **STAB-11** (timeouts, retry, duplicate submit): timeout/fallback behavior is covered by ASR/NLP tests; the documented 45-second ASR and 50-second client waits are not independently timed in this environment.
- Transcripts reach the same extraction pipeline. [BUG-001 and BUG-002](PHASE_2_SARVESH_STABILIZATION_EVIDENCE.md) reproduced with fallback text. BUG-003 reproduced with mocked model responses. Neither exercise measured live speech quality.

## Blockers

- `B-005` (no licensed audio / live provider key), `B-017` as referenced by the plan; Flutter/Android device absent on this host; `B-003`, `B-006`, `B-014`, `B-016` remain.

## Handoff

Siddhesh needs STAB-09 and STAB-10 evidence before signing off [STAB-11](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-3). Service tests alone leave microphone recovery, device timing and WER open.
