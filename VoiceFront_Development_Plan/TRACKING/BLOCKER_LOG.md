# Blocker Log

## Known Baseline Blockers and Risks

| ID | Date opened | Owner | Severity | Blocker / finding | Impact | Next action | Target |
|---|---|---|---|---|---|---|---|
| B-001 | 2026-12-24 | Siddhesh | High | Working tree contains many modified/untracked source files; current tests reflect working tree, not clean commit `e8a586b` | Baseline and merge attribution are uncertain | Review/classify changes, agree release baseline and commit candidate with team | 2026-12-25 |
| B-002 | 2026-12-24 | Dhiren | High | RESOLVED 2026-12-24: Flutter toolchain, `flutter analyze`, widget tests and Android ARM64 debug Kotlin compilation were verified in the available environment | Client build/static/test evidence is no longer missing | Closed; retain command evidence for release | 2026-12-24 |
| B-003 | 2026-12-24 | Sarvesh | Medium | Playwright expects `chromium_headless_shell-1243`, while installed managed builds are 1208 and 1254; explicit Chrome channel works | Default `p.chromium.launch()` fails; browser E2E depends on `QA_CHROMIUM_CHANNEL=chrome` | Pin/install the Playwright-matched browser or standardize and document the approved channel/version | 2026-12-25 |
| B-004 | 2026-12-24 | Sarvesh | High | RESOLVED 2026-12-24: deterministic route policy aborts external requests and records them as findings without modifying fixtures; timeout no longer occurs | Offline QA/publish browser proof is green | Closed; regression coverage is in QA tests and browser E2E | 2026-12-24 |
| B-005 | 2026-12-24 | Aayush | Medium | UPDATED 2027-01-06: offline text/fallback harness and regression are complete, but no licensed real-audio clips or live Groq quota/key exist in the repository/environment | WER, live audio quality and live ASR/NLP comparisons cannot be claimed; deterministic fallback is measured | Supply at least 20 licensed/consented clips per locale and an approved Groq key/quota, then run the audio manifest evaluation and live benchmarks; otherwise sign off with the blocked-live note | 2027-01-06 |
| B-006 | 2026-12-24 | Sarvesh | Medium | Live S3/CloudFront smoke test requires human-approved credentials and infrastructure state | Publication is verified only with stubbed AWS until then | Prepare staging checklist; run human-approved smoke test and compare bytes | 2027-01-05 |
| B-007 | 2026-12-24 | Siddhesh | Medium | No holidays or availability were confirmed; 25 Dec and 1 Jan are planned as working dates | Team capacity or date coverage may change | Confirm availability; carry forward with preserved IDs if unavailable | 2026-12-25 |
| B-008 | 2026-12-24 | Siddhesh | Medium | Abstract includes deferred features absent from current code (IndicLID/IndicXlit, FAISS/CodeBERT, Postgres, Next.js, k-NN, Maps, 50 rules) | Scope ambiguity could cause false claims | Maintain explicit deferred list and request scope change before adding work | Ongoing |
| B-009 | 2026-12-24 | Sarvesh | Medium | RESOLVED 2026-12-26: branch-local baseline lacked the axe-core asset at `services/qa-service/node_modules/axe-core/axe.min.js` | Branch-local browser audit could not run | Asset present on `main`; QA suite 33 passed | 2026-12-26 |
| B-010 | 2026-12-24 | Sarvesh | Medium | RESOLVED 2026-12-26: branch-local baseline noted `beautifulsoup4` absent from QA service requirements | Branch-local QA tests could not import `bs4` | `services/qa-service/requirements.txt` includes `beautifulsoup4>=4.12` on `main` | 2026-12-26 |
| B-011 | 2026-12-24 | Sarvesh | Medium | RESOLVED 2026-12-26: branch-local baseline lacked `tests/e2e/test_versioned_publish.py` | Versioned publish E2E could not run | File present on `main` | 2026-12-26 |
| B-012 | 2026-12-25 | Dhiren | Medium | RESOLVED 2026-12-26: Flutter SDK was absent from Dhiren's host | DHI-02 incremental QA-shape hardening could not be verified there | Flutter 3.47.2 / Dart 3.13.2 available on `main`; `flutter analyze --fatal-infos` clean and `flutter test` 9 passed | 2026-12-26 |
| B-013 | 2026-12-24 | Aayush | High | RESOLVED 2026-12-26: (recorded as B-009 on Aayush's branch) branch-local environment lacked pytest/FastAPI/Pydantic/multipart/Groq/tenacity | Branch-local ASR pytest could not run | Main environment has the dependencies; ASR suite 26 passed | 2026-12-26 |
| B-014 | 2026-12-27 | Sarvesh | Medium | Docker daemon is unavailable and the `docker compose` v2 plugin is absent; `docker-compose` v5.6.0 exists and `docker-compose -f infra/docker/docker-compose.dev.yml config` passes | Compose container runtime was not smoke-tested during SID-04; isolated uvicorn processes were used for the five-service health checkpoint | Run the Compose build/runtime check in SAR-08 on a host with an available Docker daemon; keep isolated-process evidence until then | 2027-01-01 |
| B-015 | 2026-12-28 | Siddhesh | Medium | `RateLimiter` stores and checks hits in memory per process, and `_client_ip()` trusts the first `X-Forwarded-For` value | Multi-replica deployments multiply effective limits (N times D-18 values); a spoofed forwarded header can evade per-IP limits if ingress does not sanitize it | Keep SID-05 evidence and SID-08 configuration guidance explicit; before multi-replica or direct internet deployment, define a trusted-proxy policy and use a shared limiter store or ingress-level rate limiting, subject to D-09/human decision | 2027-01-01 |
| B-016 | 2026-12-31 | Sarvesh | Medium | Terraform CLI and AWS CLI are not installed on this host (`terraform: not found`, `aws: not found`) | SAR-09 `fmt`/`validate`/`plan` and provider/output checks were not run; no live staging plan can be approved from this host | Run on an approved host/CI after installing the CLIs; capture `fmt`, `validate`, and plan exits; a human must review and perform any apply (`D-05`) | 2027-01-05 |
| B-017 | 2027-01-06 | Aayush | Medium | Live voice rehearsal cannot be executed without licensed audio, live Groq credentials/quota, and completed SID-11/DHI-11 rehearsal inputs | AAY-12 live rehearsal evidence is blocked; deterministic simulator-to-NLP fallback and service regression are verified | Run rehearsal when B-005 inputs and SID-11/DHI-11 are available; record actual transcript/WER and rehearsal results | 2027-01-06 |
| B-018 | 2027-01-01 | Dhiren | High | OPEN. Flutter cannot find an Android SDK, emulator or Android device on this host. No adb or Gradle installation was detected. | DHI-10 through DHI-12 can verify Flutter behavior with mocks and web builds. Android compilation, microphone permission and audio, WebView and TalkBack remain unverified for this revision. | On an Android host run `flutter build apk --debug`, then test grant, denial, background during permission/recording, empty capture, 30-second stop, preview and TalkBack. Supply consented audio and approved access for live ASR under B-005. | 2027-01-06 |

## Verification Notes

| Date | Task | Note |
|---|---|---|
| 2026-12-31 | `SID-10` | Security regression passed with workspace-local temp (`84 passed, 1 skipped`); the skip is `B-014` because the Docker daemon is unavailable. Browser E2E passed with system Chrome `159.0.8154.113` and `QA_CHROMIUM_CHANNEL=chrome` (`2 passed`). `B-003` remains the managed-Chromium limitation; no new product blocker was introduced. |
| 2026-12-31 | `SID-12` | Final regression green for offline/demo scope: root `210 passed, 5 skipped`, service suites `26/7/9/39/35`, security `84 passed, 1 skipped`, Flutter analyze clean and `17 passed`, browser E2E `2 passed`. Release decision remains PARTIAL; `B-001`, `B-003`, `B-005`, `B-006`, `B-008`, `B-014`, and `B-015` stay open with next actions in `SID-12_FINAL_HANDOVER_EVIDENCE.md`. |
| 2026-12-31 | `SAR-09`-`SAR-12` | Static Terraform hardening tests `5 passed`; QA `39`, publish `35`, failure propagation `8`, browser E2E `2 passed in 49.21s` with Chrome `159.0.8154.113`, security `89 passed, 1 skipped`, schema drift PASS, Compose config exit `0`. Compose runtime and live AWS were not executed (`B-014`, `B-006`); Terraform/AWS CLIs were absent (`B-016`); staging remains NOT READY and overall release remains PARTIAL. |

## New Blocker Template

| Field | Value |
|---|---|
| Blocker ID | B-XXX |
| Date opened | YYYY-MM-DD |
| Owner | Name |
| Severity | Low / Medium / High / Critical |
| Task IDs affected | IDs |
| Finding and evidence | Command/log/file explanation |
| Impact and dependent owners | Impact |
| Mitigation attempted | What was tried |
| Next action | Concrete action |
| Target / review date | YYYY-MM-DD |
| Status | OPEN / WORKAROUND / RESOLVED / DEFERRED |

## Escalation Rules

- Critical blockers stop affected integration work and trigger a change-log entry the same day.
- A blocker affecting another track is communicated directly to that owner and recorded before end of day.
- A proof that fails twice for the same reason stops and becomes a blocker report; do not change the design silently.
- Resolved blockers retain their history and resolution evidence.
