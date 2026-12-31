# Evaluation results

Recorded on 2026-12-03; rerun and updated on 2026-12-24. Report each run by input set, mode, and environment.

## Extraction

Run python -m pytest tests/integration/test_schema_f1.py -q -s from services/nlp-service.

| Metric | Offline gold set, 10 briefs |
|---|---:|
| Schema validity | 90% |
| Shop-name accuracy | 100% |
| Category accuracy | 100% |
| Product recall | 100% |
| Price agreement | 100% |

Shop-name accuracy was 0% in the December 3 baseline. The regression test and its threshold are unchanged.

The HTTP evaluator in scripts/evaluate_multilingual.py scored 5 of 5 synthetic holdout briefs as usable in each of English, Hindi, and Marathi in fallback mode. The separate development set scored 10 of 10 in English, 9 of 10 in Hindi, and 10 of 10 in Marathi. The Hindi miss was a category prediction. These briefs have explicit shop, product, price, city, and hours. Live language quality and accuracy on freeform audio still require measurement.

Contract verification on 2026-12-24 confirmed that `shop_id` is accepted for compatibility but ignored and not persisted by ASR or NLP, and that Flutter does not send it. Negative-path tests now cover missing, blank, and over-limit NLP input; non-empty structured `invalid_fields`; and invalid `version_id` values for QA and publish. Results: contract suite 59 passed, root suite 164 passed with 3 skipped, NLP suite 7 passed, and schema-drift check passed. Removal or persistence of `shop_id` remains a D-13 human decision.

## Browser QA and publish

Run RUN_BROWSER_PIPELINE=1 with Chromium and axe-core available, then run python -m pytest tests/e2e/test_versioned_publish.py -q. Set QA_CHROMIUM_CHANNEL=chrome to use locally installed Chrome.

The local HTTP publish test passed with real browser QA and stubbed AWS clients. It verified that failed or unavailable QA prevents upload, a passing upload is byte-identical to the preview, and a later audit reuses a verified repair. External and network resource requests are now aborted deterministically and recorded as findings. A direct run against `fixture-bad.html` produced 65 findings across five viewports; `fixture-good.html` produced 10 findings (broken-image and blocked-resource errors at each width) because its seed image still points to `via.placeholder.com`. The fixture was not edited.

Both opt-in tests passed on 2026-12-24 with `QA_CHROMIUM_CHANNEL=chrome` (`2 passed in 113.61s`). The browser matrix covered 15 category-language combinations at five widths and found no critical issues on those 75 renders. The standard Python suites reported 213 passed with three opt-in tests skipped (root 139, ASR 25, NLP 7, layout 2, QA 24, publish 16). Flutter static analysis, the chat-shell widget test, and Android ARM64 debug Kotlin compilation passed. After adding backend response-contract validation and tests, `flutter analyze --no-pub` reported no issues and all 8 Flutter tests passed. Compose configuration validation passed. The Docker daemon was unavailable for a Compose runtime smoke test.

## Release checks needing their own run

- Live Groq text and audio benchmarks. Supply at least 20 consented or licensed clips per language. Record WER and recovery of prices and contact information per language.
- Lighthouse lab scores and manual storefront review, including keyboard navigation, zoom, and screen-reader checks.
- Android device rehearsal and live S3/CloudFront publication for each language. This includes CDN latency and a byte comparison against the audited artifacts.
- A separate FAISS/CodeBERT comparison against verified SQLite repair reuse.
- Repository-wide Ruff lint and format cleanup. The focused syntax and correctness checks on changed Python files passed.

## Release Candidate Evidence (measured 2026-12-31)

Environment: Windows host, Python 3.14, Flutter 3.47.2 / Dart toolchain for the client,
system Google Chrome `159.0.8154.113` for browser QA, and offline/stubbed AWS clients.
No target is recorded as a result.

| Check | Command | Measured result |
|---|---|---|
| Root suite | `python -m pytest tests -q --basetemp .tmp/sid11-root` | `210 passed, 5 skipped in 118.68s`; exit 0 |
| ASR service | `python -m pytest services/asr-service/tests -q` | `26 passed in 3.29s`; exit 0 |
| NLP service | `python -m pytest services/nlp-service/tests -q` | `7 passed in 3.27s`; exit 0 |
| Layout service | `python -m pytest tests -q --basetemp .tmp/sid11-layout` (service cwd) | `9 passed in 9.72s`; exit 0 |
| QA service | `python -m pytest tests -q --basetemp ..\..\.tmp\sid11-qa` (service cwd) | `39 passed in 7.18s`; exit 0 |
| Publish service | `python -m pytest services/publish-service/tests -q` | `35 passed in 5.21s`; exit 0 |
| Failure propagation | `python -m pytest tests/e2e/test_failure_propagation.py -q --basetemp .tmp/sid11-failure` | `8 passed in 5.77s`; exit 0 |
| Security regression | `python -m pytest tests/security -q --basetemp .tmp/sid10-security-rs -rs` | `84 passed, 1 skipped in 7.23s`; exit 0; skip is Docker daemon unavailable (`B-014`) |
| Browser E2E | `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q --basetemp .tmp/sid10-e2e` | `2 passed in 220.86s`; exit 0 |
| Flutter analyze | `flutter analyze --no-pub` in `voicefront` | `No issues found!` (108.3s); exit 0 |
| Flutter tests | `flutter test --no-pub` in `voicefront` | `+17: All tests passed!`; exit 0 |
| Schema drift | `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift`; exit 0 |
| Compose config | `docker-compose -f infra/docker/docker-compose.dev.yml config --quiet` | exit 0 (Docker credential-config access warning only) |

The five skips in the standard root run are explicit: the two opt-in
`tests/e2e/test_versioned_publish.py` tests (run separately above and passed), the
opt-in browser integration checkpoint, the opt-in Lighthouse test (`LIGHTHOUSE=1`), and
the Docker-runtime container hardening test (`B-014`). No skip is reported as PASS.

## Release-Candidate Rehearsal Checklist

1. Confirm the fixed five-service topology, ports, routes, and schema drift:
   `python scripts/check_invariants.py --rule schema-drift`.
2. Run the standard root and service suites with workspace-local `--basetemp`; keep the
   opt-in browser/security results separate and record exact skip reasons.
3. Text demo: submit an English/Hindi/Marathi brief; if `GROQ_API_KEY` is absent, verify
   the explicit `NLP mode=fallback` path and do not describe it as live.
4. Voice demo: with an Android device/emulator available, record WAV, verify multipart
   `audio_file`/`recording.wav`/`audio/wav`, and confirm unsupported-platform and
   permission notices when the device is unavailable. Never present simulator output as
   live transcription.
5. Browser demo: run with `QA_CHROMIUM_CHANNEL=chrome`, verify no critical violations is
   the pass rule, inspect repaired output and version headers, and keep blocked external
   resources visible as findings.
6. Publish demo: run the stubbed QA-gated publish path and verify exact audited bytes;
   only a human-approved environment may run live S3/CloudFront publication.
7. Record every command, exit code, skip reason, browser version, and unresolved blocker in
   `VoiceFront_Development_Plan/TRACKING/`.

## Rehearsal Backup Plan

- **No Groq key/network:** use deterministic NLP fallback and label the mode; ASR live mode
  must fail closed with `503`, not fabricate content.
- **No browser/Chrome channel:** retain the browser E2E evidence and use fixture-based QA
  tests; report the exact `B-003` limitation rather than claiming browser proof.
- **No Docker daemon:** keep `docker-compose config` evidence and static hardening tests;
  mark container runtime proof as `B-014` blocked.
- **No Android device:** use host-side Flutter contract/widget tests and present the
  pre-generated seed bundles/text flow; mark device rehearsal as blocked.
- **No AWS credentials:** use stubbed publish tests and never call live publication a
  verified result (`B-006`).
- **Interrupted demo:** use pre-generated artifacts under `data/seed/rendered_bundles/` and
  the recorded proof commands; do not alter fixtures or weaken tests.
