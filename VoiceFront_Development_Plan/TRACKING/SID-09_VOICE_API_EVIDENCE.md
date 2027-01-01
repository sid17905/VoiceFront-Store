# SID-09 Voice Integration and API Documentation Evidence

- **Date measured:** 2026-12-31
- **Planned task date:** 2027-01-02
- **Owner:** Siddhesh
- **Task:** `SID-09`
- **Module:** M09/M11 Integration/Docs
- **Scope:** Verify the Flutter-to-ASR-to-NLP request shapes, failure behavior, timeout/locale handling, and reconcile API/environment documentation without secrets.
- **Result:** PASS for the request-shape and documentation acceptance criteria. Live Android device/emulator rehearsal is environment-blocked and recorded below.

## Acceptance Criteria

| Criterion | Result | Evidence |
|---|---|---|
| Client request shape matches ASR and NLP contracts | PASS | Multipart and JSON assertions in `voicefront/test/backend_contract_test.dart`; source trace in `voicefront/lib/services/voicefront_backend_service.dart`; ASR `26 passed`, NLP `7 passed`. |
| Failure response behavior is documented | PASS | `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md` documents ASR/NLP failure codes, client simulation rejection, malformed-response mapping, and preserved error envelopes. |
| No secrets are written to docs | PASS | `docs/procedure/environment.md` and `API_CONTRACTS.md` contain placeholders only and no credential values. |

## Request-Shape Verification

| Stage | Verified behavior |
|---|---|
| Flutter ASR multipart | `POST /v1/asr/transcribe` with field `audio_file`, filename `recording.wav`, MIME `audio/wav`, normalized `language` field, and `X-Request-ID` header. Client timeout is 50 seconds. |
| ASR server validation | Requires `audio_file`; accepts supported audio extension/MIME and magic bytes; caps body at 25 MB; restricts language hints to `en`, `hi`, `mr`; live path waits up to 45 seconds. |
| ASR mode handling | Default `ASR_MODE=live`; missing/unavailable upstream returns `503 ASR_UPSTREAM_UNAVAILABLE`. `ASR_MODE=simulator` is explicit and labels `mode: simulator`; the Flutter client rejects it as `503 ASR_SIMULATOR_MODE`. |
| Transcript to NLP | After a live transcript, the client places it in the prompt field. `extractStorefront()` sends JSON `{prompt, language}` plus `X-Request-ID`; it does not send `transcript` or `shop_id`. |
| NLP request/response | Server accepts exactly one of `prompt`/`transcript`; empty input is `400 EMPTY_PROMPT`, over 4000 chars is `422 PROMPT_TOO_LONG`; response contains `storefront_spec`, `is_valid`, `raw_prompt`, and structured `invalid_fields`. |
| Typed errors | Flutter preserves status, `error_code`, and `message`; missing/malformed response fields become `502 INVALID_RESPONSE`; malformed `invalid_fields` objects are rejected. |

## Documentation Updates

- `docs/procedure/environment.md` was rewritten to the actual runtime variables, defaults, modes, bundle/SQLite paths, publish configuration, and Flutter compile-time defines.
- Deferred/inactive settings (Postgres, Redis, FAISS, IndicBERT, Next.js, Maps, legacy QA variables) are explicitly labelled inactive instead of being presented as current.
- `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md` now records the Flutter multipart details, timeout, normalized language, transcript-to-extract payload, and client error mapping.

## Commands and Measured Results

| Command | Result |
|---|---|
| `python -m pytest services/asr-service/tests -q` | `26 passed in 3.29s`; exit 0 (offline/fallback mode context) |
| `python -m pytest services/nlp-service/tests -q` | `7 passed in 3.27s`; exit 0 (offline/fallback mode context) |
| `flutter analyze --no-pub` in `voicefront` | `No issues found!`; exit 0 |
| `flutter test --no-pub` in `voicefront` | `+17: All tests passed!`; exit 0; includes WAV multipart and NLP payload contracts |

## Device and Tool Limitations

- Flutter 3.47.2/Dart toolchain is available locally and host-side analysis/tests pass.
- `adb devices` was attempted, but the sandbox denied creation of `\.android` (`Cannot mkdir '\.android': Permission denied`); Android device/emulator rehearsal and microphone permission flow were not run.
- Live Groq ASR/NLP quality was not measured in this offline test pass; simulator/fallback behavior is explicitly separated from live behavior.
- The Android emulator host alias remains `10.0.2.2`; a host-side test is not claimed as an emulator/device proof.

## Findings and Carry-Forward

- No code defect was found in the client request shape; existing contract tests cover multipart filename/MIME, language normalization, prompt/language JSON, and typed error propagation.
- Device rehearsal remains an external environment limitation. No new fixed route/port/contract changed.
- Legacy `.env.example` files still mention deferred settings; runtime code and `environment.md` now identify them as inactive. Updating examples belongs to the owning configuration/deployment task.

## Changed Files

- `docs/procedure/environment.md`
- `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md`
- `VoiceFront_Development_Plan/TRACKING/SID-09_VOICE_API_EVIDENCE.md`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`
- `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`
