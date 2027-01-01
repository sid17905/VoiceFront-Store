# Acceptance Criteria

## Universal Task Criteria

A task is `COMPLETED` only when all of the following are true:

- The assigned steps and scope are implemented in the owned files.
- The listed task tests and affected regression suites pass, or unavailable checks have explicit `BLOCKED` evidence.
- The Astra prompt has been executed and every FAIL finding is fixed or recorded as a blocker.
- No invariant, fixed route/port, schema SSOT rule, test integrity rule or secret-handling rule was violated.
- Modified files, commands/results and handoff notes are recorded.

## Module Acceptance Criteria

### M00 Baseline and Scope

- Baseline commands/results are reproducible and recorded.
- Dirty-tree changes are classified; scope assumptions are explicit.

### M01 Contracts and Lifecycle

- All five service routes, schemas, headers and error paths match `INTEGRATION/API_CONTRACTS.md`.
- `X-Storefront-Version` flows correctly from layout to QA to publish.
- Schema-drift check passes.

### M02 ASR

- Audio validation rejects unsupported, empty, malformed and oversized input.
- Live mode fails honestly when unavailable; simulator mode is explicit and clearly labeled.
- Language handling is consistent with the client; any multilingual limitation is documented.
- Real WER is reported only from licensed clips and measured live runs.

### M03 NLP

- Gold-set and edge-case tests pass without weakened thresholds.
- Invalid/ungrounded fields are returned in structured `invalid_fields`.
- Fallback and live modes are distinguished in measurement.
- Multilingual text behavior is reported by locale and mode.

### M04 Layout

- All five categories and fallback render safely.
- Supported locales render correct `lang`, labels and content.
- XSS, JSON-LD, version storage and missing-data tests pass.
- Component-mode output respects locale and the mode decision is recorded.

### M05 QA and Repair

- All active rules map to working axe-core or custom checks.
- Critical violations determine `passed` according to D-19.
- Repairs are counted only after re-audit and fact-preservation checks.
- SQLite history/reuse behaves safely and browser execution is reproducible or explicitly blocked.

### M06 Publish

- Failed QA returns 409; unavailable/invalid QA blocks publication with 5xx.
- Only a passing stored version can upload; uploaded bytes equal audited bytes.
- S3 prefix isolation and version validation pass.
- Live AWS is marked verified only after an approved smoke test.

### M07 Flutter

- Chat -> NLP -> draft -> layout -> QA -> preview -> publish path matches service contracts.
- Android recording is verified or accurately marked blocked; unsupported platforms fail clearly.
- QA/repair versions and publish gating behave correctly.
- Local history handles save/reload/errors.
- Static analysis/widget tests/build are reported honestly.

### M08 Security and Persistence

- Protected routes enforce API key and production fails closed.
- Rate limits/body caps/CORS behavior is verified.
- Documentation does not claim user auth, multi-tenancy or server DB unless implemented.

### M09 Integration and CI

- All five health endpoints respond together.
- Text, voice, browser QA, repair, publish gate and failure propagation evidence is recorded.
- CI commands match repository layout; skipped opt-in tests are explicit.

### M10 Infrastructure

- Compose model contains all five services and consistent volumes/health checks.
- Container hardening is verified.
- Terraform validates/plans without an agent running `apply`.
- Runbook includes startup, health, deploy, rollback and credential checklist.

### M11 Release

- Full regression results, measured metrics, known limitations and deferred features are documented.
- Rehearsal and backup/offline fallback are completed.
- Final status is PASS only where evidence exists; remaining blockers are explicit.

## Release Gate

Release is **READY** only if all P0 tasks are `COMPLETED` or approved as external `BLOCKED`, no critical publish/security defect remains, and the final rehearsal is recorded. Otherwise the release status is **PARTIAL** with an explicit blocker and next-action list.

## Release-Candidate Assessment (measured 2026-12-31)

**Release gate: PARTIAL.** Core code paths and measured proofs are green, but remaining
owner tasks, live AWS/audio/device proofs, and infrastructure limitations are unresolved.

| Module | Status | Evidence / remaining action |
|---|---|---|
| M00 Baseline and scope | PARTIAL | Baseline and scope records exist; working-tree/untracked source state remains a release-control item (`B-001`). |
| M01 Contracts and lifecycle | PASS | Schema drift passes; root suite `210 passed, 5 skipped`; fixed routes/ports and error envelopes verified. |
| M02 ASR | PARTIAL | ASR `26 passed`; live WER and licensed clips remain blocked (`B-005`); AAY-05 onward not started. |
| M03 NLP | PARTIAL | NLP `7 passed`; offline gold-set results are recorded; live quality and AAY-03/04/06/07/08 onward remain incomplete. |
| M04 Layout | PASS with limitation | Layout `9 passed`; 5-category/3-locale matrix evidence exists; approved-component mode stays explicit-only. |
| M05 QA and repair | PASS with environment limit | QA `39 passed`; browser E2E `2 passed`; managed Chromium remains `B-003`; system Chrome path is verified. |
| M06 Publish | PARTIAL | Publish `35 passed`; QA gate and stubbed upload are verified; live S3/CloudFront is `B-006` blocked. |
| M07 Flutter | PARTIAL | Flutter analyze clean and `17 passed`; Android device/emulator rehearsal is blocked by environment permissions; DHI-06 onward incomplete. |
| M08 Security and persistence | PASS with residual risk | Security `84 passed, 1 skipped`; auth fail-closed and body caps verified; process-local limiter/XFF risk remains `B-015`; no user-auth/DB claim made. |
| M09 Integration and CI | PARTIAL | Failure propagation `8 passed`; browser and root suites pass; repository Ruff/format debt and incomplete owner integration tasks remain. |
| M10 Infrastructure | PARTIAL | Compose config exits 0; Docker daemon runtime proof is `B-014` blocked; Terraform/runbook carry-forward remains (SAR-09/11). |
| M11 Release | PARTIAL | RC metrics and rehearsal checklist are recorded; final sign-off waits on carry-forward owner work and explicit external blockers. |

The detailed command results and rehearsal/backup plan are in `docs/results.md`.

## Final Sign-Off (measured 2026-12-31)

**Decision: PARTIAL — release is not READY.**

| Final criterion | Result | Evidence |
|---|---|---|
| Results are measured and linked to commands | PASS | Final commands/results in `TRACKING/SID-12_FINAL_HANDOVER_EVIDENCE.md` and `docs/results.md`. |
| Skipped tests are explicit | PASS | Root/security skip reasons are recorded; no opt-in or unavailable check is counted as pass. |
| Remaining blockers have next actions | PASS | `TRACKING/BLOCKER_LOG.md` and handover evidence list `B-001`, `B-003`, `B-005`, `B-006`, `B-008`, `B-014`, `B-015` with next actions. |
| No task silently removed | PASS | Incomplete AAY/DHI/SAR task IDs remain visible in `PROGRESS_TRACKER.md` and carry-forward table. |
| Final regression | PASS for offline/demo scope | Root `210 passed, 5 skipped`; service suites `26/7/9/39/35`; security `84 passed, 1 skipped`; Flutter `17 passed`; browser `2 passed`; schema drift and `git diff --check` pass. |
| Rehearsal and backup | PARTIAL | Offline checklist/backup plan recorded; live Android/device and live AWS rehearsals remain blocked by environment/human approval. |

Handover summary and remaining work are recorded in
`VoiceFront_Development_Plan/TRACKING/SID-12_FINAL_HANDOVER_EVIDENCE.md`.
