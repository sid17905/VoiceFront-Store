# Progress Tracker

## Status Values

`NOT STARTED` · `IN PROGRESS` · `BLOCKED` · `IN REVIEW` · `TESTING` · `COMPLETED` · `DEFERRED`

## Current Progress Table

| Task ID | Planned date | Owner | Module | Task | Effort | Status | Evidence / carry-forward |
|---|---|---|---|---|---|---|---|
| `SID-01` | 2026-12-24 | Siddhesh | M00 Integration/Baseline | Baseline inventory and integration proof record | 2h | COMPLETED | Evidence recorded in `docs/proofs.json`, `docs/results.md` and the audit report; root suite 120 passed, 3 skipped. |
| `AAY-01` | 2026-12-24 | Aayush | M02 ASR | ASR baseline, validation checks and mode audit | 2h | COMPLETED | ASR baseline and validation audit retained; ASR suite: 36 passed, 1 warning in 1.27s. |
| `DHI-01` | 2026-12-24 | Dhiren | M04/M07 Baseline | Layout and Flutter baseline verification | 2h | COMPLETED | Layout suite 2 passed; prior Flutter analyze/widget test and Android ARM64 debug Kotlin compilation passed. |
| `SAR-01` | 2026-12-24 | Sarvesh | M05/M06 Baseline | QA/publish baseline and browser dependency diagnosis | 2h | COMPLETED | QA 24 passed; publish 16 passed; browser dependency isolated as B-003. |
| `SID-02` | 2026-12-25 | Siddhesh | M01 Contracts | Audit shared contracts and standard error envelopes | 6h | COMPLETED | All five services use the top-level error envelope, request-ID/CORS headers, and fixed route paths; NLP request model consolidated; contract tests 34 passed, root 139 passed, browser E2E 2 passed. |
| `AAY-02` | 2026-12-25 | Aayush | M02 ASR | Align language selection, detected-language reporting and normalization | 6h | COMPLETED | Language hints, detected-language reporting and normalization verified; ASR suite: 36 passed, 1 warning in 1.27s. |
| `DHI-02` | 2026-12-25 | Dhiren | M07 Flutter | Flutter text flow and rendering contract verification | 6h | COMPLETED | Backend service calls now validate locale, JSON envelopes, ASR/NLP/layout/QA/publish response shapes, versions, and malformed responses; persisted language is restricted to supported locales. Flutter analyze reported no issues; 8 tests passed, including new backend contract coverage. |
| `SAR-02` | 2026-12-25 | Sarvesh | M05/M06 QA/Publish | Deterministic browser fixture handling and publish QA gate | 7h | COMPLETED | `_install_resource_policy()` preserves blocked-resource findings; QA 24 passed, publish 16 passed, browser E2E 2 passed; B-004 resolved. |
| `SID-03` | 2026-12-26 | Siddhesh | M01 Contracts | Resolve optional fields and strengthen contract tests | 6h | COMPLETED | `shop_id` traced and documented as accepted-but-ignored/not persisted across Flutter, ASR, and NLP; negative-path tests cover missing/blank/overlong prompts, structured `invalid_fields`, and invalid version IDs. Contract 59, root 164 passed / 3 skipped, NLP 7 passed, schema drift PASS. D-13 remains open for removal or persistence. |
| `AAY-03` | 2026-12-26 | Aayush | M03 NLP | Live extraction audit and structured invalid fields | 6h | COMPLETED | NLP audit completed: structured invalid_fields, retry/grounding checks and shared Groq client verified; NLP suite: 17 passed, 1 warning in 1.15s; I-A5 PASS. |
| `DHI-03` | 2026-12-26 | Dhiren | M04 Layout | Complete localized approved-component rendering | 7h | NOT STARTED | — |
| `SAR-03` | 2026-12-26 | Sarvesh | M05 QA | QA rule coverage audit and decision on rule-count scope | 6h | NOT STARTED | — |
| `SID-04` | 2026-12-28 | Siddhesh | M01/M09 Integration | Artifact lifecycle and integrated service health checkpoint | 6h | NOT STARTED | — |
| `AAY-04` | 2026-12-28 | Aayush | M03 NLP | NLP edge-case tests and evaluation dataset baseline | 6h | COMPLETED | Edge-case tests and offline evaluator verified; development 30/30 and holdout 15/15 usable in fallback. |
| `DHI-04` | 2026-12-28 | Dhiren | M04 Layout | Component-mode decision and full layout matrix | 6h | NOT STARTED | — |
| `SAR-04` | 2026-12-28 | Sarvesh | M05/M06 QA/Publish | Repair confirmation and byte-identical publication verification | 6h | NOT STARTED | — |
| `SID-05` | 2026-12-29 | Siddhesh | M08 Security | Security/auth scope and production fail-closed verification | 6h | NOT STARTED | — |
| `AAY-05` | 2026-12-29 | Aayush | M02 ASR | Multilingual normalization, simulator and explicit failure behavior | 6h | COMPLETED | Devanagari/currency normalization, explicit simulator warning/mode and fail-closed ASR errors verified; ASR suite: 36 passed, 1 warning in 1.27s. |
| `DHI-05` | 2026-12-29 | Dhiren | M07 Flutter | Android voice flow and unsupported-platform behavior | 7h | NOT STARTED | — |
| `SAR-05` | 2026-12-29 | Sarvesh | M05/M06 | SORT/LEARN SQLite verification and publish configuration validation | 6h | NOT STARTED | — |
| `SID-06` | 2026-12-30 | Siddhesh | M08 Data/Security | Persistence decision and unused-helper closure | 5h | NOT STARTED | — |
| `AAY-06` | 2026-12-30 | Aayush | M03 NLP | Fallback multilingual extraction and fixture evaluation | 6h | COMPLETED | Fallback category defect fixed; all 45/45 multilingual fixtures usable in fallback; gold thresholds pass. |
| `DHI-06` | 2026-12-30 | Dhiren | M07 Flutter | Draft editing, localization and invalid-field UX | 6h | NOT STARTED | — |
| `SAR-06` | 2026-12-30 | Sarvesh | M05/M06 | Repair-learning scope decision and S3/CloudFront safety verification | 6h | NOT STARTED | — |
| `SID-07` | 2026-12-31 | Siddhesh | M09 Integration | Failure propagation and CI integration gate | 7h | NOT STARTED | — |
| `AAY-07` | 2026-12-31 | Aayush | M02/M03 Evaluation | Audio/text benchmark harness and honest measurement | 7h | COMPLETED | Offline benchmark harness run: gold n=10 (fallback), multilingual n=45; audio/WER BLOCKED by B-005 (no fabricated WER). |
| `DHI-07` | 2026-12-31 | Dhiren | M07 Flutter | QA report, repair, preview and local-workspace lifecycle | 6h | NOT STARTED | — |
| `SAR-07` | 2026-12-31 | Sarvesh | M05/M06/M09 | Browser QA report and controlled publish smoke evidence | 7h | NOT STARTED | — |
| `SID-08` | 2027-01-01 | Siddhesh | M08/M11 Security/Docs | API-key workflow verification and documentation reconciliation | 6h | NOT STARTED | — |
| `AAY-08` | 2027-01-01 | Aayush | M02/M03 Verification | ASR error scenarios and NLP live/fallback measurement | 6h | COMPLETED | ASR timeout/oversize error paths and NLP error scenarios verified; ASR suite: 36 passed, 1 warning in 1.27s; NLP suite: 17 passed, 1 warning in 1.15s; live comparison blocked B-005. |
| `DHI-08` | 2027-01-01 | Dhiren | M07/M04 | Client configuration, errors and maps-scope decision | 6h | NOT STARTED | — |
| `SAR-08` | 2027-01-01 | Sarvesh | M10 Infrastructure | Compose build/runtime and container hardening checks | 6h | NOT STARTED | — |
| `SID-09` | 2027-01-02 | Siddhesh | M09/M11 Integration/Docs | Voice integration coordination and API documentation | 6h | NOT STARTED | — |
| `AAY-09` | 2027-01-02 | Aayush | M09 Integration | Voice pipeline integration support and transcript-to-spec verification | 6h | COMPLETED | Voice pipeline contract verified: 9 passed, 1 warning in 2.02s; multipart language normalization, simulator transcript to NLP fallback, and live 503 no-fabrication checks pass. |
| `DHI-09` | 2027-01-02 | Dhiren | M07 Flutter | Client accessibility and usability check | 6h | NOT STARTED | — |
| `SAR-09` | 2027-01-02 | Sarvesh | M10 Infrastructure | Terraform plan and deployment configuration decision | 6h | NOT STARTED | — |
| `SID-10` | 2027-01-04 | Siddhesh | M09 Integration/Security | Browser E2E coordination and security regression | 7h | NOT STARTED | — |
| `AAY-10` | 2027-01-04 | Aayush | M09 Performance | Voice/NLP latency and fallback path measurement | 6h | COMPLETED | Repeated fallback timings recorded (30 repetitions; 450 direct calls/locale); timeout audit PASS with client > server; live latency blocked B-005. |
| `DHI-10` | 2027-01-04 | Dhiren | M07 Release Hardening | Final platform-scope decision and Flutter regression | 7h | NOT STARTED | — |
| `SAR-10` | 2027-01-04 | Sarvesh | M09/M05 | Integrated browser/failure-path verification and final QA report | 7h | NOT STARTED | — |
| `SID-11` | 2027-01-05 | Siddhesh | M11 Release | Release-candidate metrics and rehearsal preparation | 7h | NOT STARTED | — |
| `AAY-11` | 2027-01-05 | Aayush | M02/M03 Release Candidate | Resolve carried ASR/NLP defects and update service notes | 7h | COMPLETED | Carried defects fixed (service-category ordering, explicit timeouts, body-size cap); service notes updated; ASR 36 passed, 1 warning in 1.27s; NLP 17 passed, 1 warning in 1.15s; voice 9 passed, 1 warning in 2.02s. |
| `DHI-11` | 2027-01-05 | Dhiren | M04/M07 Release Candidate | Resolve carried layout/client defects for release candidate | 7h | NOT STARTED | — |
| `SAR-11` | 2027-01-05 | Sarvesh | M10/M11 Release Candidate | Deployment runbook, staging decision and carried QA/publish fixes | 7h | NOT STARTED | — |
| `SID-12` | 2027-01-06 | Siddhesh | M11 Release | Final regression, rehearsal sign-off and handover report | 6h | NOT STARTED | — |
| `AAY-12` | 2027-01-06 | Aayush | M11 Release | Final ASR/NLP regression and voice rehearsal support | 6h | COMPLETED | Final regression: ASR 36 passed, 1 warning in 1.27s; NLP 17 passed, 1 warning in 1.15s; voice 9 passed, 1 warning in 2.02s; gold thresholds pass; all 45/45 multilingual usable; live rehearsal blocked B-005/B-009. |
| `DHI-12` | 2027-01-06 | Dhiren | M11 Release | Final layout/Flutter regression and rehearsal support | 6h | NOT STARTED | — |
| `SAR-12` | 2027-01-06 | Sarvesh | M11 Release | Final QA/publish regression and release readiness confirmation | 6h | NOT STARTED | — |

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
