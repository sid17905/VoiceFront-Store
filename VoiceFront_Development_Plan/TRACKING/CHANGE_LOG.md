# Change Log

This log records plan, scope, ownership, date, status and evidence changes. Do not silently edit a task away.

## Initial Plan Record — 2026-12-23

- Created the calendar plan on Wednesday, 23 December 2026; the team later shifted execution to Thursday, 24 December 2026 through Wednesday, 6 January 2027.
- The user approved plan generation and delegated closely related role assignment.
- The user explicitly assigned **Siddhesh as Integration Lead**.
- Assigned closely related ownership tracks:
  - Siddhesh: Architecture, contracts, security, integration and release.
  - Aayush: ASR, NLP and multilingual extraction.
  - Dhiren: Layout rendering and Flutter client.
  - Sarvesh: QA/repair, publish and infrastructure.
- Recorded current investigation baseline from the working tree:
  - Root tests: 120 passed, 3 skipped.
  - ASR: 11 passed.
  - NLP: 7 passed.
  - Layout: 2 passed.
  - QA: 23 passed.
  - Publish: 16 passed.
  - Standard total: 179 passed, 3 skipped.
  - Schema-drift check: passed.
  - Gated Chrome-channel localized matrix: passed.
  - Gated versioned publish/repair test: failed because the bad fixture's external image timed out offline; QA returned 500 and publish returned 502.
  - Flutter static analysis/test: not verified in this environment.
- Added mandatory daily failures/findings reporting, blocker tracking and carry-forward rules.

## Schedule Update — 2026-12-23

- At the team's request, execution start moved from Wednesday, 23 December 2026 to Thursday, 24 December 2026.
- All 12 planned working dates shifted forward by one working date; the plan now ends Wednesday, 6 January 2027.
- Task IDs, ownership, effort estimates, dependencies and acceptance criteria are unchanged.
- Daily execution directories and all master, individual, integration and tracking date references were updated.

## Implementation Evidence — 2026-12-24

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-24 | Siddhesh | Status / Evidence | `SID-01`, `AAY-01`, `DHI-01`, `SAR-01` | `NOT STARTED` | `COMPLETED` | Baseline commands and audit evidence recorded; all Python suites, schema drift, Flutter checks and browser prerequisites were diagnosed. |
| 2026-12-24 | Siddhesh | Status / Evidence | `AAY-02` | `NOT STARTED` | `COMPLETED` | Language hints normalized to `en|hi|mr`; detected language no longer falls back to the request hint; currency and Unicode digits normalized; ASR 25 passed. |
| 2026-12-24 | Siddhesh | Status / Evidence | `SAR-02` | `NOT STARTED` | `COMPLETED` | Deterministic external-resource policy preserves findings; QA 24, publish 16 and browser E2E 2 passed. |
| 2026-12-24 | Siddhesh | Blocker | `B-002`, `B-004` | Open | Resolved | Flutter checks passed; offline browser timeout removed and regression-tested. |
| 2026-12-24 | Siddhesh | Blocker | `B-003` | Generic missing browser | Exact Playwright version mismatch | Version 1243 is expected; installed builds are 1208/1254; Chrome channel is the current workaround. |
| 2026-12-24 | Siddhesh | Status / Evidence | `SID-02` | `NOT STARTED` | `COMPLETED` | Centralized top-level errors for HTTP/validation/domain/unexpected failures; fixed middleware request-ID and CORS ordering; enforced one NLP prompt source; consolidated `NlpExtractRequest`; contract 34, root 139, browser E2E 2 passed. |
| 2026-12-24 | Siddhesh | Status / Evidence | `SID-03` | `NOT STARTED` | `COMPLETED` | Traced `shop_id`: Flutter does not send it; ASR and NLP accept but ignore it and do not persist or echo it. Documented this compatibility behavior in both API contract files without claiming persistence. Added negative-path tests for missing/blank/overlong prompts, structured `invalid_fields`, and invalid QA/publish version IDs; contract 59, root 164 passed / 3 skipped, NLP 7 passed, schema drift passed. |
| 2026-12-24 | Siddhesh | Finding / Dependency | `SID-03`, `D-13` | Unspecified | Compatibility-only, ignored | `shop_id` remains in request models for backward compatibility. Removing it or implementing persistence still requires the human sign-off required by D-13; no persistence is claimed. |
| 2026-12-24 | Siddhesh | Status / Evidence | `DHI-02` | `NOT STARTED` | `COMPLETED` | Flutter backend calls now enforce supported locales and validate service response/error shapes, layout version headers, QA repair pairing, and publish URLs. Added `backend_contract_test.dart`; `flutter analyze --no-pub` reported no issues and all 8 Flutter tests passed. |
| 2026-12-25 | Dhiren | Finding / Evidence | `DHI-02` | `violations` entries in `qa_report` were not validated; the result card cast each item to `rule_id as String` | QA `violations` entries are validated (malformed entries yield 502 `INVALID_RESPONSE`) and result-card finding parsing is defensive; added malformed-violation contract test (9 Flutter tests total) | Re-verified on 2026-12-25 with Flutter 3.47.2 / Dart 3.13.2 (CI-pinned version): `flutter analyze --fatal-infos` reported no issues and `flutter test` passed all 9 tests. |
| 2026-12-25 | Dhiren | Blocker | `B-012` | Open | Resolved | Flutter 3.47.2 SDK matched to CI was installed in the session; analyze and 9 tests passed. |

## Implementation Evidence — 2026-12-25

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-25 | Dhiren | Finding / Evidence | `DHI-02` | `violations` entries in `qa_report` were not validated; the result card cast each item to `rule_id as String` | QA `violations` entries are validated (malformed entries yield 502 `INVALID_RESPONSE`) and result-card finding parsing is defensive; added malformed-violation contract test (9 Flutter tests total) | Re-verified on 2026-12-25 with Flutter 3.47.2 / Dart 3.13.2: `flutter analyze --fatal-infos` reported no issues and `flutter test` passed all 9 tests. |
| 2026-12-25 | Dhiren | Blocker | `B-012` | Open | Resolved | Flutter 3.47.2 SDK matched to CI was available; analyze and 9 tests passed. |
| 2026-12-25 | Sarvesh | Status / Evidence | `SAR-03` / 2026-12-26 / Sarvesh | NOT STARTED | COMPLETED | Audited all 19 active rules: 10 axe-core + 9 custom, all mapped; unknown custom checks now raise `QA_RULE_NOT_IMPLEMENTED`; direct browser audits produced 10 findings on `fixture-good.html` and 65 on `fixture-bad.html`; release scope remains 19 rules. |
| 2026-12-25 | Sarvesh | Status / Evidence | `SAR-04` / 2026-12-28 / Sarvesh | NOT STARTED | COMPLETED | Added repair-confirmation/fact-preservation and byte-identity tests; browser E2E verified repaired-version headers, exact uploaded bytes, 409 failed-QA rejection, and 502 unavailable-QA rejection with no upload. QA 33 passed, publish 18 passed, browser E2E 2 passed. |

## Integration Evidence — 2026-12-26

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-26 | Siddhesh | Integration | `AAY-01`, `AAY-02`, `DHI-02`, `SAR-01`..`SAR-04` | Branches diverged from `main` | Teammate work integrated into `main` | Fetched `origin/Aayush`, `origin/Dhiren`, and `origin/Sarvesh` into `branches/` worktrees. Aayush's `whisper_engine.py` fail-closed tenacity fix is already present on `main` (`e1692a0`) and verified (ASR 26 passed). Integrated Dhiren's DHI-02 QA `violations` shape validation, defensive result-card parsing, and 9th Flutter contract test. Integrated Sarvesh's SAR-01..04 browser-channel helper, fail-closed unknown custom check, rule-inventory/repair-contract/byte-identity tests, and evidence docs. Measured on `main`: contract 63 passed, root 168 passed / 3 skipped, NLP 7 passed, ASR 26 passed, QA 33 passed, publish 18 passed, browser E2E 2 passed, Flutter analyze clean and 9 tests passed. |

## Integration Evidence — 2026-12-27

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-27 | Siddhesh | Status / Evidence | `SID-04` / 2026-12-28 / Siddhesh | `NOT STARTED` | `COMPLETED` | Added `INTEGRATION/M1_INTEGRATION_CHECKPOINT.md` with lifecycle diagram and measured health/lifecycle evidence. All five `/health` endpoints returned 200; offline NLP fallback -> layout returned UUIDv4 version with byte-matching generated bundle; QA stored a repaired revision separately; publish enforced fresh QA and uploaded exact bytes with stubbed AWS; `I-A6` import check passed. Measured on `main`: root `174 passed, 4 skipped`, contract `63 passed`, browser lifecycle `1 passed`, `tests/e2e/test_versioned_publish.py` `2 passed`, `docker-compose config` exit 0. Docker daemon unavailable (`B-014`). |

## Implementation Evidence â€” 2026-12-28

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-28 | Sarvesh | Status / Evidence | `SAR-05` / 2026-12-29 / Sarvesh | `NOT STARTED` | `COMPLETED` | SQLite history/learning now tolerate corrupt, unwritable and locked databases without crashing QA; stale or unsupported learned rows are filtered by requested rule and deterministic fixer; SORT tie behavior is verified; publish requires domain, S3 bucket, CloudFront distribution and valid region before upload. Measured: QA `39 passed`, publish `26 passed`, browser versioned publish/repair E2E `1 passed`, schema drift PASS. Evidence in `TRACKING/SAR-05_SQLITE_PUBLISH_CONFIG_EVIDENCE.md`. |

## Security Evidence — 2026-12-28

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-28 | Siddhesh | Status / Evidence | `SID-05` / 2026-12-29 / Siddhesh | `NOT STARTED` | `COMPLETED` | Added `TRACKING/SID-05_SECURITY_EVIDENCE.md`; hardened chunked body handling and scrape fail-closed fallback; documented Compose/env key wiring. Publish and scrape reject missing/invalid keys with `401 UNAUTHORIZED`, accept valid keys, and fail closed under `ENV=production` with `503 AUTH_NOT_CONFIGURED`. Exact `python -m pytest tests/security -q`: `73 passed`; focused unauthorized tests: `2 passed`; route-auth module: `11 passed`; contract: `63 passed`; root: `191 passed, 4 skipped`; service suites: ASR 26, NLP 7, layout 2, QA 33, publish 18 passed; invariant checks and Compose config passed. |
| 2026-12-28 | Siddhesh | Scope / Decision | `D-03`, `SID-05` | API-key scope with rate limits | Confirmed API-key-only scope | End-user account authentication, roles, JWT/session handling and multi-tenancy remain deferred; architecture documentation now states this explicitly and makes no user-auth claim. |
| 2026-12-28 | Siddhesh | Finding / Decision | `D-08`, `SID-05` | D-08 wording says `X-Internal-Token` | Current contract/implementation use `X-API-Key`; reconciliation needed | `docs/DECISIONS.md` D-08 conflicts with D-03 and the fixed API contract. No header or contract was changed silently; human/owner confirmation is needed to update D-08 wording. |
| 2026-12-28 | Siddhesh | Blocker | `B-015`, `SID-05`, `SID-08`, `SID-10` | Not recorded | OPEN residual risk | `RateLimiter` state is per-process/in-memory (effective limits multiply by replicas) and `_client_ip()` trusts the first `X-Forwarded-For` value. Recorded in `BLOCKER_LOG.md`; no SID-05 acceptance blocker. |

## Persistence Evidence — 2026-12-29

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-29 | Siddhesh | Status / Evidence | `SID-06` / 2026-12-30 / Siddhesh | `NOT STARTED` | `COMPLETED` | Added `TRACKING/SID-06_PERSISTENCE_EVIDENCE.md`; labeled `database.py`, `auth.py` and `tenant.py` as unwired placeholders; documented actual storage in `README.md` and `ARCHITECTURE_OVERVIEW.md`. Repository-wide import/symbol/dependency closure checks exited 0 with 0 matches; `I-S1` secrets check and helper syntax compile passed; no helper code deleted. |
| 2026-12-29 | Siddhesh | Scope / Decision | `D-03`, `D-09`, `D-13`, `SID-06` | Implicit persistence assumptions | Explicitly deferred scope | User accounts, server-side shop/account DB, Postgres, Redis, JWT/session auth and multi-tenancy remain deferred unless explicitly requested; QA SQLite stays optimization-only; `shop_id` remains accepted-but-ignored. No new `DECISION NEEDED` entry required. |
| 2026-12-29 | Siddhesh | Finding / Carry-forward | `B-008`, `SID-08`, `SAR-06`, `SID-06` | Stale design/env references | Recorded for reconciliation | Legacy docs under `docs/procedure/` and `docs/v2/` and the publish/QA `.env.example` files still mention Postgres, Redis or FAISS. README/architecture now label those docs as planning history; full doc/config cleanup stays with `SID-08` and `SAR-06` because those files are outside SID-06 ownership. |

## Failure Propagation Evidence — 2026-12-30

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-30 | Siddhesh | Status / Evidence | `SID-07` / 2026-12-31 / Siddhesh | `NOT STARTED` | `COMPLETED` | Added `TRACKING/SID-07_FAILURE_PROPAGATION_EVIDENCE.md`; added failure-propagation tests for ASR/NLP/layout/QA/publish and client non-200 propagation; publish blocks failed/unavailable QA before upload; every tested failed gate is logged. Measured: failure suite `8 passed`; security `74 passed`; root `200 passed, 4 skipped`; service suites ASR 26, NLP 7, layout 2, QA 33, publish 18; browser opt-in `2 passed` with `QA_CHROMIUM_CHANNEL=chrome`; Flutter analyze clean and 13 tests passed. |
| 2026-12-30 | Siddhesh | CI Review | `SID-07`, `I-P2` | CI lint and integration install commands did not match the repository state | CI commands/paths aligned | Pinned `ruff==0.16.6` and restricted the lint gate to `E9,F63,F7,F82` because the full repository has 184 pre-existing Ruff findings and 75 unformatted files; integration install now uses `jinja2==3.1.4` instead of conflicting layout/QA Playwright pins. Browser and Lighthouse skips are explicit opt-ins (`RUN_BROWSER_PIPELINE=1`, `LIGHTHOUSE=1`). |
| 2026-12-30 | Siddhesh | Finding / Carry-forward | `SID-07`, `B-003`, `B-014`, `SAR-07`, `APP-10` | Local browser/Docker/lint limitations | Recorded for handoff | `B-003` managed Chromium remains unavailable locally; documented Chrome channel passes. `B-014` Docker daemon/v2 remains unavailable locally; `docker-compose config` exits 0. Repository-wide Ruff/format cleanup remains outside SID-07 ownership. No new decision is required. |

## Implementation Evidence — 2026-12-29

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-29 | Sarvesh | Scope / Decision | `SAR-06`, `D-09`, `D-07`, `I-A7` | Learning scope ambiguous | SQLite verified-patch reuse confirmed; FAISS/CodeBERT deferred unless scope changes | The implemented learning mechanism is `history.py` + `learn_engine.py` SQLite reuse of confirmed fixes; no FAISS/CodeBERT dependency or index claims are made. |
| 2026-12-29 | Sarvesh | Status / Evidence | `SAR-06` / 2026-12-30 / Sarvesh | `NOT STARTED` | `COMPLETED` | Added S3/CloudFront safety verification: CloudFront hostname validation occurs before upload, polling client errors are wrapped as `PUBLISH_S3_FAILED`/`502`, timeout no longer reports a live URL, and tests cover upload → invalidate → poll ordering, prefix isolation, and traversal rejection. Measured: publish `35 passed`, QA `39 passed`, validator/security `28 passed`; evidence in `TRACKING/SAR-06_S3_CLOUDFRONT_SAFETY_EVIDENCE.md`. |
## Status Update - 2026-12-28

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-28 | Dhiren | Status | `DHI-03` / 2026-12-26 / Dhiren | `NOT STARTED` | `IN PROGRESS` | Started the explicitly requested Dhiren 2026-12-26 daily execution sheet after merging `origin/main` into `Dhiren`. |
| 2026-12-28 | Dhiren | Integration | `Dhiren` branch | Behind `origin/main` | `origin/main` merged at `50b69e8` | Fetched `origin/main` (`5b46e1a`) and merged it into `Dhiren`; preserved both branches' tracking evidence while resolving conflicts. |
| 2026-12-28 | Dhiren | Status / Evidence | `DHI-03` / 2026-12-26 / Dhiren | `IN PROGRESS` | `COMPLETED` | `render_components()` now honors `locale`, emits the requested `<html lang>`, localizes approved-component labels in memory, and preserves locale through fallback rendering; router passes locale when component mode is enabled. Added en/hi/mr component, fallback, escaping, monolithic-locale, and router tests. Layout-service `7 passed`; root layout `49 passed`; safe-render `9 passed`; 5x3 matrix smoke PASS. |
| 2026-12-28 | Dhiren | Status | `DHI-04` / 2026-12-28 / Dhiren | `NOT STARTED` | `IN PROGRESS` | Started the 2026-12-28 Dhiren plan after confirming `origin/main` is already contained in `Dhiren`; running both render modes across 5 categories x 3 locales and auditing all 84 approved variants. |
| 2026-12-28 | Dhiren | Decision | `DHI-04` / `LAYOUT_APPROVED_COMPONENTS` | Default `0` | Remain `0` | Monolithic and component-mode outputs both render across 5 categories x 3 locales, but component mode still lacks monolithic meta description and matching section anchors (`#hours`, and services `#products`/`#services`). Keep the Compose default at `0`; component mode remains explicit-only for QA. |
| 2026-12-28 | Dhiren | Status / Evidence | `DHI-04` / 2026-12-28 / Dhiren | `IN PROGRESS` | `COMPLETED` | Full matrix passed (30 page renders), all 84 approved variants inventoried and every category has all four sections, and the all-variant hi/mr audit found/fixed the final English component label. Added `DHI-04_LAYOUT_MATRIX.md` and `test_layout_matrix.py`; layout-service `9 passed`, matrix test `2 passed`, root layout `49 passed`, Ruff clean. |
| 2026-12-28 | Dhiren | Status | `DHI-05` / 2026-12-29 / Dhiren | `NOT STARTED` | `IN PROGRESS` | Started the explicitly requested 2026-12-29 Dhiren plan after confirming `origin/main` (`5b46e1a`) is already contained in `Dhiren`. |
| 2026-12-28 | Dhiren | Status / Evidence | `DHI-05` / 2026-12-29 / Dhiren | `IN PROGRESS` | `COMPLETED` | Implemented Android permission-result continuation, explicit permission/empty/audio/unsupported-platform notices, and ASR 503/422 mapping. Added `backend_contract_test.dart` WAV multipart coverage and `voice_flow_test.dart` platform/error coverage. `flutter analyze` clean; `flutter test` 13 passed; `git diff --check` passed. Android build/device verification remains unavailable without Android SDK/emulator. Evidence: `TRACKING/DHI-05_VOICE_FLOW.md`. |

## Implementation Evidence — 2026-12-30

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-30 | Sarvesh | Status / Evidence | `SAR-07` / 2026-12-31 / Sarvesh | `NOT STARTED` | `COMPLETED` | Real-browser localized matrix and versioned publish/repair E2E passed: `2 passed in 47.84s` with system Chrome 159.0.8154.113 and `QA_CHROMIUM_CHANNEL=chrome`. Verified failed-QA `409`, unavailable-QA `502`, repaired-version behavior, and byte-identical stubbed upload; QA `39 passed`, publish `35 passed`, schema drift PASS. Live AWS smoke remains stub-only and is recorded as `B-006`. Evidence in `TRACKING/SAR-07_BROWSER_QA_PUBLISH_SMOKE_EVIDENCE.md`. |
| 2026-12-30 | Sarvesh | Status / Evidence | `SAR-08` / 2027-01-01 / Sarvesh | `NOT STARTED` | `COMPLETED` | Compose config exited `0` and produced 283 lines; five services, fixed ports, health checks, volume paths, read-only mounts, non-root Dockerfiles, QA Playwright/axe wiring, and publish QA dependency were verified by `tests/security/test_container_hardening.py` (`10 passed, 1 skipped`); validators `28 passed`. Docker build/start/runtime was not run because the daemon is unavailable; recorded honestly as `B-014`. Evidence in `TRACKING/SAR-08_COMPOSE_CONTAINER_HARDENING_EVIDENCE.md`. |

## Implementation Evidence — 2026-12-31

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-31 | Siddhesh | Status / Evidence | `SID-08` / 2027-01-01 / Siddhesh | `NOT STARTED` | `COMPLETED` | `TRACKING/SID-08_OPERATOR_KEY_EVIDENCE.md` records the client 401 prompt/retry trace, in-memory key handling, HTTPS/localhost guard, and stale-document reconciliation. Measured: publish `35 passed`; Flutter analyze clean; Flutter `17 passed`. |
| 2026-12-31 | Siddhesh | Code / Security | `SID-08` | Empty key treated as an attached key; 403 had no typed code | Non-empty key only; `403 INSECURE_API_HOST` | `VoiceFrontBackendService.publish()` now blocks only a non-empty key over non-HTTPS remote hosts and exposes a typed failure for the client. |
| 2026-12-31 | Siddhesh | Documentation | `SID-08` | `docs/v2/IMPLEMENTATION_COMPLETE.md` claimed 100% functional/production-ready; architecture omitted client key guard | `IMPLEMENTATION_COMPLETE.md` reconciled; architecture updated with key workflow/limitations | Removed unsupported claims, recorded actual five-service baseline, 19 active QA rules, current three-screen client, stubbed-AWS limitation, and deferred scope. `docs/procedure/environment.md` is flagged for SID-09. |

| 2026-12-31 | Siddhesh | Status / Evidence | `SID-09` / 2027-01-02 / Siddhesh | `NOT STARTED` | `COMPLETED` | `TRACKING/SID-09_VOICE_API_EVIDENCE.md` records verified multipart ASR shape, transcript-to-extract payload, timeout/locale handling, and typed errors. Measured: ASR `26 passed`, NLP `7 passed`, Flutter analyze clean, Flutter `17 passed`. Android device/emulator check remains environment-blocked. |
| 2026-12-31 | Siddhesh | Documentation | `SID-09` | `docs/procedure/environment.md` described deferred Postgres/Redis/FAISS/Next.js settings as active; API contract omitted Flutter multipart/transcript flow | Environment reference rewritten to actual variables/defaults/inactive settings; API contracts updated with client request/error behavior | Runtime code and Compose are now the source for documented variables; no secret values added. |

| 2026-12-31 | Siddhesh | Status / Evidence | `SID-10` / 2027-01-04 / Siddhesh | `NOT STARTED` | `COMPLETED` | `TRACKING/SID-10_BROWSER_SECURITY_EVIDENCE.md` records security `84 passed, 1 skipped` and browser E2E `2 passed in 220.86s` with system Chrome `159.0.8154.113`. Skip is known `B-014` Docker daemon limitation; initial temp permission error was environmental and resolved with workspace `--basetemp`; no new product blocker. |

| 2026-12-31 | Siddhesh | Status / Evidence | `SID-11` / 2027-01-05 / Siddhesh | `NOT STARTED` | `COMPLETED` | `TRACKING/SID-11_RELEASE_CANDIDATE_EVIDENCE.md` and `docs/results.md` aggregate measured RC results: root `210 passed, 5 skipped`; ASR 26, NLP 7, layout 9, QA 39, publish 35, failure propagation 8, security `84 passed, 1 skipped`, browser 2, Flutter 17; schema drift and Compose config pass. Release gate remains PARTIAL with carry-forward IDs preserved. |
| 2026-12-31 | Siddhesh | Release criteria | `SID-11`, `M00`–`M11` | Module status was not reconciled to current evidence | `ACCEPTANCE_CRITERIA.md` records PASS/PARTIAL and explicit blockers | Added module assessment, rehearsal checklist/backup plan, and owner carry-forward list; no unfinished task was marked complete. |

| 2026-12-31 | Siddhesh | Status / Evidence | `SID-12` / 2027-01-06 / Siddhesh | `NOT STARTED` | `COMPLETED` | Final regression and handover recorded in `TRACKING/SID-12_FINAL_HANDOVER_EVIDENCE.md`: root `210 passed, 5 skipped`; ASR 26, NLP 7, layout 9, QA 39, publish 35, security `84 passed, 1 skipped`, Flutter analyze clean/17 tests, browser 2 passed; schema drift and diff check pass. Release decision remains PARTIAL. |
| 2026-12-31 | Siddhesh | Release sign-off | `SID-12`, `M11` | Release decision unresolved | Explicit `PARTIAL` decision with blocker/next-action handover | Updated master plan, tracker, blocker log, and acceptance criteria; incomplete AAY/DHI/SAR IDs remain visible and no task was silently removed. |
| 2026-12-31 | Sarvesh | Status / Evidence | `SAR-09` / 2027-01-02 / Sarvesh | `NOT STARTED` | `COMPLETED` | Private S3/OAC, CloudFront `GET`/`HEAD`, scoped bucket policy, outputs, and deployment checklist verified statically; `tests/security/test_terraform_hardening.py` `5 passed`, security `89 passed, 1 skipped`. Terraform/AWS CLIs are absent, so `fmt`/`validate`/`plan` were not run and no apply occurred (`B-016`). Evidence in `TRACKING/SAR-09_TERRAFORM_DEPLOYMENT_DECISION_EVIDENCE.md`. |
| 2026-12-31 | Sarvesh | Status / Evidence | `SAR-10` / 2027-01-04 / Sarvesh | `NOT STARTED` | `COMPLETED` | QA `39 passed`, publish `35 passed`, failure propagation `8 passed`, browser E2E `2 passed in 49.21s` with Chrome `159.0.8154.113`, security `89 passed, 1 skipped`. Environment failures were separated from product results; no new QA/publish defect found. Evidence in `TRACKING/SAR-10_FINAL_QA_FAILURE_PATH_EVIDENCE.md`. |
| 2026-12-31 | Sarvesh | Status / Evidence | `SAR-11` / 2027-01-05 / Sarvesh | `NOT STARTED` | `COMPLETED` | Added the deployment/staging/rollback runbook and credential checklist using actual ports, env variables, and paths; Compose config exit `0`; QA `39`/publish `35` passed. Staging is explicitly NOT READY/BLOCKED by `B-006`, `B-014`, and `B-016`. Evidence in `TRACKING/SAR-11_DEPLOYMENT_RUNBOOK_EVIDENCE.md`. |
| 2026-12-31 | Sarvesh | Status / Evidence | `SAR-12` / 2027-01-06 / Sarvesh | `NOT STARTED` | `COMPLETED` | Final QA `39`, publish `35`, failure propagation `8`, browser `2`, security `89 passed, 1 skipped`, schema drift PASS, and diff check PASS; failed QA cannot publish and repair/SQLite reuse remain intact. Overall release remains PARTIAL pending live/environment blockers. Evidence in `TRACKING/SAR-12_FINAL_QA_PUBLISH_RELEASE_EVIDENCE.md`. |
| 2026-12-31 | Sarvesh | Blocker | `B-016`, `SAR-09`, `SAR-11`, `SAR-12` | Not recorded | OPEN environment limitation | `terraform` and `aws` CLIs are absent on this host (`terraform: not found`, `aws: not found`); `fmt`/`validate`/`plan` could not run. Recorded in `BLOCKER_LOG.md`; no agent apply occurred. |

## Aayush AAY-03 to AAY-12 Implementation Evidence — 2026-12-31

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-31 | Aayush | Status / Evidence | `AAY-03` (2026-12-26, Aayush) | `NOT STARTED` | `COMPLETED` | Structured `invalid_fields`, retry/grounding checks and shared Groq client audit verified; NLP suite 17 passed, 1 warning in 1.15s; I-A5 PASS. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-04` (2026-12-28, Aayush) | `NOT STARTED` | `COMPLETED` | Edge-case tests and explicit offline evaluator prerequisites added; development 30/30, holdout 15/15 usable in fallback. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-05` (2026-12-29, Aayush) | `NOT STARTED` | `COMPLETED` | Normalization, explicit simulator warning/mode and ASR fail-closed timeout mapping verified; ASR suite 36 passed, 1 warning in 1.27s; IndicLID/IndicXlit documented deferred. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-06` (2026-12-30, Aayush) | `NOT STARTED` | `COMPLETED` | Fixed Hindi/Marathi services category ordering; all 45/45 multilingual fixtures usable in fallback; gold thresholds pass. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-07` (2026-12-31, Aayush) | `NOT STARTED` | `COMPLETED` | Added offline voice-pipeline benchmark; gold n=10 and multilingual n=45 measured; audio/WER explicitly BLOCKED by B-005 (no fabricated WER). |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-08` (2027-01-01, Aayush) | `NOT STARTED` | `COMPLETED` | Added ASR oversized-body 413 and upstream-timeout 503 tests plus NLP timeout fallback test; ASR 36 passed, 1 warning in 1.27s; NLP 17 passed, 1 warning in 1.15s; live comparison blocked B-005. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-09` (2027-01-02, Aayush) | `NOT STARTED` | `COMPLETED` | Added voice contract tests (9 passed, 1 warning in 2.02s); multipart language normalization, simulator transcript to NLP fallback, and live 503 no-fabrication path verified; no Flutter files edited. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-10` (2027-01-04, Aayush) | `NOT STARTED` | `COMPLETED` | Added repeated latency script (30 repetitions); timeout audit PASS (NLP 25/30 s, ASR 25/45/50 s); live latency blocked B-005. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-11` (2027-01-05, Aayush) | `NOT STARTED` | `COMPLETED` | Resolved carried category/timeout/size-cap defects; updated results and architecture service notes; all Aayush suites pass. |
| 2026-12-31 | Aayush | Status / Evidence | `AAY-12` (2027-01-06, Aayush) | `NOT STARTED` | `COMPLETED` | Final regression: ASR 36 passed, 1 warning in 1.27s; NLP 17 passed, 1 warning in 1.15s; voice 9 passed, 1 warning in 2.02s; gold thresholds pass; live rehearsal blocked B-005/B-017; no unverified live claim. |

## Dhiren — 2027-01-01

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2027-01-01 | Dhiren | Integration | Local `Dhiren` branch | `9ea202d` | `f0efa0e` | Merged `origin/main` at `1690391`. Both tracker conflicts resolved with all Dhiren entries preserved. The merged tree matched main. |
| 2027-01-01 | Dhiren | Status | `DHI-06` / 2026-12-30 | NOT STARTED | IN PROGRESS | Baseline G2 and F1 green. All 17 Flutter tests passed. Using the frozen extraction contract while AAY-03 and AAY-06 remain open. |
| 2027-01-01 | Dhiren | Evidence | `DHI-06` / 2026-12-30 | IN PROGRESS | COMPLETED | Draft validation checks off-screen fields and keeps incomplete rows on save. Five new widget tests passed. F1 reported no issues and all 22 Flutter tests passed. |
| 2027-01-01 | Dhiren | Status | `DHI-07` / 2026-12-31 | NOT STARTED | IN PROGRESS | Checking version-specific QA results, local files and preview navigation after DHI-06 passed. |
| 2027-01-01 | Dhiren | Evidence | `DHI-07` / 2026-12-31 | IN PROGRESS | COMPLETED | F1 green and 33 Flutter tests passed. Tests verified separate repair reports, the publish gate, preview navigation and Windows workspace recovery after a write failure. |
| 2027-01-01 | Dhiren | Status | `DHI-08` / 2027-01-01 | NOT STARTED | IN PROGRESS | Reviewing client defaults, timeouts, safe errors, the operator key and the existing Maps deferral after DHI-07 passed. |
| 2027-01-01 | Dhiren | Evidence | `DHI-08` / 2027-01-01 | IN PROGRESS | COMPLETED | F1 green, 43 Flutter tests and 51 layout tests passed. Six configuration overrides passed. Errors use localized messages, keys require HTTPS outside local development, and Maps remains deferred. |
| 2027-01-01 | Dhiren | Status | `DHI-09` / 2027-01-02 | NOT STARTED | IN PROGRESS | Began the accessibility review on `15cadb5` with DHI-06 and DHI-07 complete. G2 passed and the baseline Flutter suite passed 43 tests. |
| 2027-01-01 | Dhiren | Evidence | `DHI-09` / 2027-01-02 | IN PROGRESS | COMPLETED | F1 green and 59 Flutter tests passed. Added 16 accessibility cases and checked three locales in Chrome with mock HTTP. The January 2 sheet records the measured targets, focus order, validation and device limits. |
| 2027-01-01 | Dhiren | Status | `DHI-10` / 2027-01-04 | NOT STARTED | IN PROGRESS | Merged `origin/main` (`cb2ebfa`) into local `Dhiren` at `38a8532`. Checking Android recorder behavior, platform limits and Flutter regression after DHI-05, DHI-07 and SID-10. |
| 2027-01-01 | Dhiren | Evidence | `DHI-10` / 2027-01-04 | IN PROGRESS | COMPLETED | F1 green, 69 Flutter tests passed and web built. Fixed interrupted recording and transcript overwrite. Chrome preserved typed text with no audio request. Android-only recording remains unverified on hardware under B-018. See the January 4 sheet. |
| 2027-01-01 | Dhiren | Status | `DHI-11` / 2027-01-05 | NOT STARTED | IN PROGRESS | DHI-08 through DHI-10 passed the available checks at `6f324e6`. Reviewing saved drafts, version history, layout parity and downstream effects of the reported extraction errors. |
| 2027-01-01 | Dhiren | Evidence | `DHI-11` / 2027-01-05 | IN PROGRESS | COMPLETED | F1 and eight layout verifiers green. Flutter 73, root layout 49 and service layout 11 passed. Fixed warning retention, grouped price entry, workspace recovery, saved links, component prices, descriptions and anchors. See January 5 for upstream BUG-001 and BUG-002. |
| 2027-01-01 | Dhiren | Status | `DHI-12` / 2027-01-06 | NOT STARTED | IN PROGRESS | Checking candidate `2e5bc40` after DHI-11, SID-11, AAY-11 and SAR-11. Running the final matrix and preparing a local current-backend rehearsal with Chrome, fallback NLP and stubbed AWS. |
| 2027-01-01 | Dhiren | Evidence | `DHI-12` / 2027-01-06 | IN PROGRESS | COMPLETED | 73 Flutter, 49 root layout and 11 service tests passed. F1, web build, 30-page matrix, L6 and versioned integration passed. Corrected the two extracted prices in Chrome. QA passed and all 6,516 bytes matched the stub upload. January 6 lists B-018, web limitations and upstream defects. |

## Change Entry Template

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| YYYY-MM-DD | Name | Scope / Schedule / Ownership / Status / Evidence / Blocker | IDs | Previous | New | Reason |

## Required Change Rules

- Preserve original task IDs.
- Do not delete unfinished tasks; carry them forward with a revised target date.
- Recalculate dependencies after any schedule or scope change.
- Update the master plan, the individual plan and affected daily sheets together.
- Record who approved scope or ownership changes.
