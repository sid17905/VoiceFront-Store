# DHI-05 Voice Flow and Unsupported-Platform Verification

**Date:** 2026-12-29  
**Owner:** Dhiren  
**Task:** `DHI-05` - Android voice flow and unsupported-platform behavior  
**Status:** COMPLETED (Flutter analysis/tests passed; Android device build/run not available)

## Scope

Traced and hardened the Flutter-to-Android recording path:

- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/android/app/src/main/kotlin/com/voicefront/voicefront/MainActivity.kt`
- `voicefront/android/app/src/main/AndroidManifest.xml`
- `voicefront/lib/services/voicefront_backend_service.dart`

## Android Recording and WAV Contract

`MainActivity` records 16 kHz mono PCM16 through `AudioRecord` with a 30-second byte cap. On stop it joins the capture thread, releases the recorder, rejects an empty PCM buffer with the explicit `empty` error code, and wraps PCM in a RIFF/WAVE header before returning it through `voicefront/recorder`.

The WAV header emitted by `wave()` declares:

- `RIFF` / `WAVE`
- PCM format (`1`), mono (`1`)
- `16000` Hz sample rate
- `32000` byte rate and `2`-byte block alignment
- `16`-bit samples
- `data` chunk size equal to the PCM byte length

`VoiceFrontBackendService.transcribe()` uploads the bytes as multipart field `audio_file`, filename `recording.wav`, content type `audio/wav`, to `POST /v1/asr/transcribe` on port `8001` with the normalized language and `X-Request-ID`. The new contract test `transcribe uploads the WAV recording with the ASR contract` verifies the multipart fields and that the WAV bytes are sent unchanged.

## Permission and Error Behavior

- Android now stores the pending `MethodChannel.Result` while `RECORD_AUDIO` is requested. `onRequestPermissionsResult()` resumes `startRecordingWithPermission()` when permission is granted and returns `permission_denied` when denied. This closes the prior path where granting permission left the recording unstarted.
- Dart maps `permission`/`permission_denied` to the localized `microphonePermission` notice, `busy` to `recordingBusy`, `empty` to `recordingEmpty`, and `audio`/`no_recording` to `recordingUnavailable`.
- ASR `503`, `ASR_SIMULATOR_MODE`, and `ASR_INVALID_RESPONSE` map to `asrUnavailable` instead of the generic transcription error. ASR `422` maps to `noSpeech`.

## Unsupported-Platform Behavior

The client only invokes the recorder channel when `!kIsWeb && defaultTargetPlatform == TargetPlatform.android`. Other platforms show the localized `recordingUnsupported` notice and do not call `start` or claim that recording succeeded. The widget test verifies that the channel is never called on Windows and that the notice is shown.

## Verification Evidence

- `git diff --check` completed with no whitespace errors.
- `flutter analyze` -> `No issues found!` (exit 0).
- `flutter test` -> `13` tests passed (exit 0), including the new WAV multipart, unsupported-platform, permission-denial, and ASR 503 tests.
- Android SDK, Gradle, `adb`, and emulator/device tooling are not installed in this environment, so `flutter build apk --debug` and a physical-device run were not executed. No physical-device success is claimed.

## Platform Limitation

Voice recording is supported only in the Android app. Web, iOS, desktop, and test/unsupported platforms must use text input and show the explicit unsupported-platform notice.

## Handoff

When an Android SDK/emulator is available, run:

```text
cd voicefront
flutter build apk --debug
```

Then perform a device/emulator check for permission grant, permission denial, stop/empty recording, 30-second auto-stop, and live ASR 503 behavior. `flutter analyze` and `flutter test` already pass. Coordinate ASR live/simulator behavior with Aayush; SID-09 owns the final voice-integration evidence.
