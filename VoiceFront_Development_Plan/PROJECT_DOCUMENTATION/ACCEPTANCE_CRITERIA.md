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
