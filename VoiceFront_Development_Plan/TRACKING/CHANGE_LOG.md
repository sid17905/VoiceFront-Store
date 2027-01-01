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
| 2026-12-31 | Aayush | Status / Evidence | `AAY-12` (2027-01-06, Aayush) | `NOT STARTED` | `COMPLETED` | Final regression: ASR 36 passed, 1 warning in 1.27s; NLP 17 passed, 1 warning in 1.15s; voice 9 passed, 1 warning in 2.02s; gold thresholds pass; live rehearsal blocked B-005/B-009; no unverified live claim. |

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
