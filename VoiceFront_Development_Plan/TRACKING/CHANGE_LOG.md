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

## Implementation Evidence — 2026-12-29

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-29 | Sarvesh | Scope / Decision | `SAR-06`, `D-09`, `D-07`, `I-A7` | Learning scope ambiguous | SQLite verified-patch reuse confirmed; FAISS/CodeBERT deferred unless scope changes | The implemented learning mechanism is `history.py` + `learn_engine.py` SQLite reuse of confirmed fixes; no FAISS/CodeBERT dependency or index claims are made. |
| 2026-12-29 | Sarvesh | Status / Evidence | `SAR-06` / 2026-12-30 / Sarvesh | `NOT STARTED` | `COMPLETED` | Added S3/CloudFront safety verification: CloudFront hostname validation occurs before upload, polling client errors are wrapped as `PUBLISH_S3_FAILED`/`502`, timeout no longer reports a live URL, and tests cover upload → invalidate → poll ordering, prefix isolation, and traversal rejection. Measured: publish `35 passed`, QA `39 passed`, validator/security `28 passed`; evidence in `TRACKING/SAR-06_S3_CLOUDFRONT_SAFETY_EVIDENCE.md`. |

## Implementation Evidence — 2026-12-30

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| 2026-12-30 | Sarvesh | Status / Evidence | `SAR-07` / 2026-12-31 / Sarvesh | `NOT STARTED` | `COMPLETED` | Real-browser localized matrix and versioned publish/repair E2E passed: `2 passed in 47.84s` with system Chrome 159.0.8154.113 and `QA_CHROMIUM_CHANNEL=chrome`. Verified failed-QA `409`, unavailable-QA `502`, repaired-version behavior, and byte-identical stubbed upload; QA `39 passed`, publish `35 passed`, schema drift PASS. Live AWS smoke remains stub-only and is recorded as `B-006`. Evidence in `TRACKING/SAR-07_BROWSER_QA_PUBLISH_SMOKE_EVIDENCE.md`. |
| 2026-12-30 | Sarvesh | Status / Evidence | `SAR-08` / 2027-01-01 / Sarvesh | `NOT STARTED` | `COMPLETED` | Compose config exited `0` and produced 283 lines; five services, fixed ports, health checks, volume paths, read-only mounts, non-root Dockerfiles, QA Playwright/axe wiring, and publish QA dependency were verified by `tests/security/test_container_hardening.py` (`10 passed, 1 skipped`); validators `28 passed`. Docker build/start/runtime was not run because the daemon is unavailable; recorded honestly as `B-014`. Evidence in `TRACKING/SAR-08_COMPOSE_CONTAINER_HARDENING_EVIDENCE.md`. |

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
