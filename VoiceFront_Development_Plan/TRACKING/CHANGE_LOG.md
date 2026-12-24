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
