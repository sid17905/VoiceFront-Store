# Progress Tracker

## Status Values

`NOT STARTED` · `IN PROGRESS` · `BLOCKED` · `IN REVIEW` · `TESTING` · `COMPLETED` · `DEFERRED`

## Current Progress Table

| Task ID | Planned date | Owner | Module | Task | Effort | Status | Evidence / carry-forward |
|---|---|---|---|---|---|---|---|
| `SID-01` | 2026-12-24 | Siddhesh | M00 Integration/Baseline | Baseline inventory and integration proof record | 2h | COMPLETED | Evidence recorded in `docs/proofs.json`, `docs/results.md` and the audit report; root suite 120 passed, 3 skipped. |
| `AAY-01` | 2026-12-24 | Aayush | M02 ASR | ASR baseline, validation checks and mode audit | 2h | COMPLETED | `/health` now reports actual `mode`; ASR suite 25 passed. |
| `DHI-01` | 2026-12-24 | Dhiren | M04/M07 Baseline | Layout and Flutter baseline verification | 2h | COMPLETED | Layout suite 2 passed; prior Flutter analyze/widget test and Android ARM64 debug Kotlin compilation passed. |
| `SAR-01` | 2026-12-24 | Sarvesh | M05/M06 Baseline | QA/publish baseline and browser dependency diagnosis | 2h | COMPLETED | QA 24 passed; publish 16 passed; browser dependency isolated as B-003. |
| `SID-02` | 2026-12-25 | Siddhesh | M01 Contracts | Audit shared contracts and standard error envelopes | 6h | COMPLETED | All five services use the top-level error envelope, request-ID/CORS headers, and fixed route paths; NLP request model consolidated; contract tests 34 passed, root 139 passed, browser E2E 2 passed. |
| `AAY-02` | 2026-12-25 | Aayush | M02 ASR | Align language selection, detected-language reporting and normalization | 6h | COMPLETED | `core/whisper_engine.py`, `core/normalize.py`, `routers/transcribe.py`, and focused tests; ASR suite 25 passed. |
| `DHI-02` | 2026-12-25 | Dhiren | M07 Flutter | Flutter text flow and rendering contract verification | 6h | COMPLETED | Backend service calls now validate locale, JSON envelopes, ASR/NLP/layout/QA/publish response shapes, versions, and malformed responses; persisted language is restricted to supported locales. Flutter analyze reported no issues; 8 tests passed, including new backend contract coverage. 2026-12-25 (Dhiren): QA `violations` entry shape is validated (malformed entries yield 502 `INVALID_RESPONSE`), result-card finding parsing is defensive, and a 9th contract test was added; re-verified on main with Flutter 3.47.2 / Dart 3.13.2: `flutter analyze --fatal-infos` reported no issues and `flutter test` passed all 9 tests (B-012 resolved). |
| `SAR-02` | 2026-12-25 | Sarvesh | M05/M06 QA/Publish | Deterministic browser fixture handling and publish QA gate | 7h | COMPLETED | `_install_resource_policy()` preserves blocked-resource findings; QA 24 passed, publish 16 passed, browser E2E 2 passed; B-004 resolved. |
| `SID-03` | 2026-12-26 | Siddhesh | M01 Contracts | Resolve optional fields and strengthen contract tests | 6h | COMPLETED | `shop_id` traced and documented as accepted-but-ignored/not persisted across Flutter, ASR, and NLP; negative-path tests cover missing/blank/overlong prompts, structured `invalid_fields`, and invalid version IDs. Contract 59, root 164 passed / 3 skipped, NLP 7 passed, schema drift PASS. D-13 remains open for removal or persistence. |
| `AAY-03` | 2026-12-26 | Aayush | M03 NLP | Live extraction audit and structured invalid fields | 6h | NOT STARTED | — |
| `DHI-03` | 2026-12-26 | Dhiren | M04 Layout | Complete localized approved-component rendering | 7h | COMPLETED | `render_components()` and router are locale-aware; en/hi/mr component pages, fallback locale propagation, and escaping are regression-tested. Layout-service 7 passed; root layout 49 passed; safe-render 9 passed; 5x3 matrix smoke passed. |
| `SAR-03` | 2026-12-26 | Sarvesh | M05 QA | QA rule coverage audit and decision on rule-count scope | 6h | COMPLETED | 19 active rules mapped: 10 axe-core + 9 custom; unknown custom checks fail closed; good fixture 10 findings, bad fixture 65; release scope remains 19 rules. Evidence in `TRACKING/SAR-02_TO_SAR-04_QA_EVIDENCE.md`. |
| `SID-04` | 2026-12-28 | Siddhesh | M01/M09 Integration | Artifact lifecycle and integrated service health checkpoint | 6h | COMPLETED | Lifecycle diagram and evidence recorded in `INTEGRATION/M1_INTEGRATION_CHECKPOINT.md`; all five health endpoints returned 200; layout -> QA -> repaired revision -> publish exact-byte upload verified offline/stubbed-AWS; cross-service import check passed. Root `174 passed, 4 skipped`; contract `63 passed`; browser lifecycle `1 passed`; Compose config passed, Docker runtime unavailable (B-014). |
| `AAY-04` | 2026-12-28 | Aayush | M03 NLP | NLP edge-case tests and evaluation dataset baseline | 6h | NOT STARTED | — |
| `DHI-04` | 2026-12-28 | Dhiren | M04 Layout | Component-mode decision and full layout matrix | 6h | COMPLETED | 5x3 matrix passed in both modes (30 page renders); all 84 approved variants inventoried (nav 22, hero 26, product_grid 19, contact 17); every category has all four sections; all-variant hi/mr audit clean after fixing one residual English label. Decision: keep `LAYOUT_APPROVED_COMPONENTS=0` because component mode still lacks meta-description and section-anchor parity. Evidence: `TRACKING/DHI-04_LAYOUT_MATRIX.md`; layout-service 9 passed; root layout 49 passed. |
| `SAR-04` | 2026-12-28 | Sarvesh | M05/M06 QA/Publish | Repair confirmation and byte-identical publication verification | 6h | COMPLETED | Confirmed repairs are re-audited and fact-checked before storage; failed repairs never store; manual outcomes remain manual; S3 bytes equal audited UTF-8 bytes; failed/unavailable QA never uploads (409/502). Measured on main: QA 33, publish 18, browser E2E 2 passed. Evidence in `TRACKING/SAR-02_TO_SAR-04_QA_EVIDENCE.md`. |
| `SID-05` | 2026-12-29 | Siddhesh | M08 Security | Security/auth scope and production fail-closed verification | 6h | COMPLETED | Security evidence recorded in `TRACKING/SID-05_SECURITY_EVIDENCE.md`; publish/scrape accept valid `X-API-Key`, reject missing/invalid keys with 401, and fail closed in production with 503 `AUTH_NOT_CONFIGURED`. Exact security suite `73 passed`; focused unauthorized `2 passed`; route auth `11 passed`; root `191 passed, 4 skipped`; contract `63 passed`; all five service suites green; Compose config passed. Residual per-process limiter/XFF risk in B-015; D-08 header wording needs reconciliation. |
| `AAY-05` | 2026-12-29 | Aayush | M02 ASR | Multilingual normalization, simulator and explicit failure behavior | 6h | NOT STARTED | — |
| `DHI-05` | 2026-12-29 | Dhiren | M07 Flutter | Android voice flow and unsupported-platform behavior | 7h | COMPLETED | Android permission grant now resumes recording; denial, empty/audio errors, unsupported platforms, and ASR 503 map to explicit localized notices. Added WAV multipart contract and widget tests. `flutter analyze` clean; `flutter test` 13 passed; `git diff --check` clean. Android build/device verification remains unavailable without Android SDK/emulator. Evidence: `TRACKING/DHI-05_VOICE_FLOW.md`. |
| `SAR-05` | 2026-12-29 | Sarvesh | M05/M06 | SORT/LEARN SQLite verification and publish configuration validation | 6h | COMPLETED | SQLite history/learn failures fail softly (corrupt/unwritable/locked DB), stale unsupported patches are never reused, ranking is stable, and incomplete publish configuration fails closed before upload. QA `39 passed`, publish `26 passed`, browser publish/repair E2E `1 passed`; evidence in `TRACKING/SAR-05_SQLITE_PUBLISH_CONFIG_EVIDENCE.md`. |
| `SID-06` | 2026-12-30 | Siddhesh | M08 Data/Security | Persistence decision and unused-helper closure | 5h | COMPLETED | Evidence in `TRACKING/SID-06_PERSISTENCE_EVIDENCE.md`; helper import/symbol searches found 0 usages; `database.py`, `auth.py` and `tenant.py` retained and labeled unwired placeholders; README/architecture document only Flutter local JSON, filesystem bundles, QA optimization SQLite and S3 artifacts. No user auth, server DB, Postgres, Redis or multi-tenancy claimed; stale design docs/env examples carried to SID-08/SAR-06 (B-008). |
| `AAY-06` | 2026-12-30 | Aayush | M03 NLP | Fallback multilingual extraction and fixture evaluation | 6h | NOT STARTED | — |
| `DHI-06` | 2026-12-30 | Dhiren | M07 Flutter | Draft editing, localization and invalid-field UX | 6h | NOT STARTED | — |
| `SAR-06` | 2026-12-30 | Sarvesh | M05/M06 | Repair-learning scope decision and S3/CloudFront safety verification | 6h | COMPLETED | SQLite verified-patch reuse is the implemented learning mechanism; FAISS/CodeBERT remains deferred per D-09 and I-A7. Publish now validates the CloudFront hostname before upload, wraps invalidation polling errors, returns `502` on poll timeout, and has explicit prefix/version/order/poll tests. Publish `35 passed`, QA `39 passed`, validator/security tests `28 passed`; evidence in `TRACKING/SAR-06_S3_CLOUDFRONT_SAFETY_EVIDENCE.md`. |
| `SID-07` | 2026-12-31 | Siddhesh | M09 Integration | Failure propagation and CI integration gate | 7h | COMPLETED | Evidence in `TRACKING/SID-07_FAILURE_PROPAGATION_EVIDENCE.md`; ASR/NLP/layout/QA/publish failure paths propagate and log; publish blocks on failed/unavailable QA before upload; Flutter contract tests preserve non-200 errors; CI commands/paths reviewed with 5-service matrix, root integration, Playwright/browser opt-in, Docker Compose config, and Flutter gates. Measured: failure suite `8 passed`; security `74 passed`; root `200 passed, 4 skipped`; service suites ASR 26, NLP 7, layout 2, QA 33, publish 18; browser opt-in `2 passed` with Chrome channel; Flutter analyze clean, 13 tests passed. Full Ruff/format debt and local `B-003`/`B-014` remain carry-forward. |
| `AAY-07` | 2026-12-31 | Aayush | M02/M03 Evaluation | Audio/text benchmark harness and honest measurement | 7h | NOT STARTED | — |
| `DHI-07` | 2026-12-31 | Dhiren | M07 Flutter | QA report, repair, preview and local-workspace lifecycle | 6h | NOT STARTED | — |
| `SAR-07` | 2026-12-31 | Sarvesh | M05/M06/M09 | Browser QA report and controlled publish smoke evidence | 7h | COMPLETED | Real-browser localized matrix and versioned publish/repair E2E passed with system Chrome 159.0.8154.113 and `QA_CHROMIUM_CHANNEL=chrome`: `2 passed in 47.84s`. QA `39 passed`, publish `35 passed`; failed-QA 409, unavailable-QA 502, repaired-version behavior, and byte-identical stubbed upload verified. Live AWS smoke remains blocked by B-006 and is explicitly stub-only. Evidence in `TRACKING/SAR-07_BROWSER_QA_PUBLISH_SMOKE_EVIDENCE.md`. |
| `SID-08` | 2027-01-01 | Siddhesh | M08/M11 Security/Docs | API-key workflow verification and documentation reconciliation | 6h | COMPLETED | Operator-key trace, one-retry 401 handling, in-memory-only key handling, HTTPS/localhost guard (`403 INSECURE_API_HOST`), and stale-doc reconciliation recorded in `TRACKING/SID-08_OPERATOR_KEY_EVIDENCE.md`. Measured: publish `35 passed`; Flutter analyze clean; Flutter `17 passed`. |
| `AAY-08` | 2027-01-01 | Aayush | M02/M03 Verification | ASR error scenarios and NLP live/fallback measurement | 6h | NOT STARTED | — |
| `DHI-08` | 2027-01-01 | Dhiren | M07/M04 | Client configuration, errors and maps-scope decision | 6h | NOT STARTED | — |
| `SAR-08` | 2027-01-01 | Sarvesh | M10 Infrastructure | Compose build/runtime and container hardening checks | 6h | COMPLETED | Compose config passed (`EXIT=0`, 283 lines); five services, fixed ports, health checks, bundle volume paths, read-only mounts, non-root Dockerfiles, and QA Playwright/axe wiring verified. Hardening tests `10 passed, 1 skipped`; validators `28 passed`. Docker build/start/runtime was not run because the daemon is unavailable (B-014). Evidence in `TRACKING/SAR-08_COMPOSE_CONTAINER_HARDENING_EVIDENCE.md`. |
| `SID-09` | 2027-01-02 | Siddhesh | M09/M11 Integration/Docs | Voice integration coordination and API documentation | 6h | COMPLETED | Verified Flutter multipart ASR shape (`recording.wav`, `audio/wav`, `language`, 50s timeout) and transcript-to-extract `{prompt, language}` payload; updated actual environment/API docs. Measured: ASR `26 passed`, NLP `7 passed`, Flutter analyze clean, Flutter `17 passed`. Android device/emulator rehearsal remains environment-blocked. Evidence in `TRACKING/SID-09_VOICE_API_EVIDENCE.md`. |
| `AAY-09` | 2027-01-02 | Aayush | M09 Integration | Voice pipeline integration support and transcript-to-spec verification | 6h | NOT STARTED | — |
| `DHI-09` | 2027-01-02 | Dhiren | M07 Flutter | Client accessibility and usability check | 6h | NOT STARTED | — |
| `SAR-09` | 2027-01-02 | Sarvesh | M10 Infrastructure | Terraform plan and deployment configuration decision | 6h | NOT STARTED | — |
| `SID-10` | 2027-01-04 | Siddhesh | M09 Integration/Security | Browser E2E coordination and security regression | 7h | COMPLETED | Security regression `84 passed, 1 skipped` (Docker daemon skip `B-014`); browser E2E `2 passed in 220.86s` with system Chrome `159.0.8154.113` and `QA_CHROMIUM_CHANNEL=chrome`. No external-network failure was misreported; `B-003` managed-Chromium limitation remains. Evidence in `TRACKING/SID-10_BROWSER_SECURITY_EVIDENCE.md`. |
| `AAY-10` | 2027-01-04 | Aayush | M09 Performance | Voice/NLP latency and fallback path measurement | 6h | NOT STARTED | — |
| `DHI-10` | 2027-01-04 | Dhiren | M07 Release Hardening | Final platform-scope decision and Flutter regression | 7h | NOT STARTED | — |
| `SAR-10` | 2027-01-04 | Sarvesh | M09/M05 | Integrated browser/failure-path verification and final QA report | 7h | NOT STARTED | — |
| `SID-11` | 2027-01-05 | Siddhesh | M11 Release | Release-candidate metrics and rehearsal preparation | 7h | COMPLETED | Evidence aggregation and rehearsal/backup plan recorded in `docs/results.md` and `TRACKING/SID-11_RELEASE_CANDIDATE_EVIDENCE.md`; acceptance criteria reconciled as PARTIAL because owner tasks and live proofs remain incomplete. Measured: root `210 passed, 5 skipped`; ASR 26, NLP 7, layout 9, QA 39, publish 35, failure propagation 8, security `84 passed, 1 skipped`, browser 2, Flutter 17; schema drift and Compose config pass. |
| `AAY-11` | 2027-01-05 | Aayush | M02/M03 Release Candidate | Resolve carried ASR/NLP defects and update service notes | 7h | NOT STARTED | — |
| `DHI-11` | 2027-01-05 | Dhiren | M04/M07 Release Candidate | Resolve carried layout/client defects for release candidate | 7h | NOT STARTED | — |
| `SAR-11` | 2027-01-05 | Sarvesh | M10/M11 Release Candidate | Deployment runbook, staging decision and carried QA/publish fixes | 7h | NOT STARTED | — |
| `SID-12` | 2027-01-06 | Siddhesh | M11 Release | Final regression, rehearsal sign-off and handover report | 6h | COMPLETED | Final regression and handover recorded in `TRACKING/SID-12_FINAL_HANDOVER_EVIDENCE.md`; release decision is PARTIAL because owner carry-forward tasks and live/external proofs remain. Measured: root `210 passed, 5 skipped`; ASR 26, NLP 7, layout 9, QA 39, publish 35, security `84 passed, 1 skipped`, Flutter 17, browser `2 passed`; schema drift/diff check pass. |
| `AAY-12` | 2027-01-06 | Aayush | M11 Release | Final ASR/NLP regression and voice rehearsal support | 6h | NOT STARTED | — |
| `DHI-12` | 2027-01-06 | Dhiren | M11 Release | Final layout/Flutter regression and rehearsal support | 6h | NOT STARTED | — |
| `SAR-12` | 2027-01-06 | Sarvesh | M11 Release | Final QA/publish regression and release readiness confirmation | 6h | NOT STARTED | — |

## Release-Candidate Carry-Forward (measured 2026-12-31)

The release gate remains `PARTIAL`; no unfinished task is silently marked complete.

| Owner | Preserved incomplete IDs | Carry-forward reason / next action |
|---|---|---|
| Aayush | `AAY-03`, `AAY-04`, `AAY-05`, `AAY-06`, `AAY-07`, `AAY-08`, `AAY-09`, `AAY-10`, `AAY-11`, `AAY-12` | Complete live/fallback measurement and voice follow-up; retain blocked audio/key evidence. |
| Dhiren | `DHI-06`, `DHI-07`, `DHI-08`, `DHI-09`, `DHI-10`, `DHI-11`, `DHI-12` | Complete client UX/accessibility/lifecycle and platform-scope follow-up. |
| Sarvesh | `SAR-09`, `SAR-10`, `SAR-11`, `SAR-12` | Complete Terraform/runbook/staging decision and final QA/publish release checks; live AWS remains `B-006`. |

## Completion Evidence Rules

- `COMPLETED` requires a command result, test output, file reference or explicit manual verification note.
- `BLOCKED` requires a blocker ID in `BLOCKER_LOG.md`, reason, impact, owner and next action.
- `DEFERRED` requires an explicit scope/change entry; never use it to hide unfinished work silently.
- The original task ID, status and evidence are retained when work carries forward.

## End-of-Day Carry-Forward Procedure

1. Collect all four member reports.
2. Validate completion evidence and adjust statuses.
3. For each unfinished task, preserve the original ID/status/evidence and record the reason and remaining work.
4. Recalculate dependencies in `INTEGRATION/DEPENDENCY_TRACKER.md`.
5. Assign a revised target date based on the next available working date and current blockers.
6. Update `MASTER_DAY_BY_DAY_PLAN.md`, the owner's `INDIVIDUAL_PLANS/<name>.md`, and the next daily execution sheets.
7. Record plan/date/ownership changes in `TRACKING/CHANGE_LOG.md` and notify affected owners.
8. If a delay affects another track, update its dependent tasks and integration checkpoints in the same change.

## Daily Report Requirement

Each owner must include actual failures, new findings, decisions needed, evidence, impact, mitigation, blockers and carry-forward requirements in the end-of-day report.
