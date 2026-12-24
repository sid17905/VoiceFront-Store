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

## Baseline Execution Update — 2026-12-24

- Recorded the first execution-day baseline in the available environment; no product source behavior was changed.
- `python scripts/verify_step.py --list`: exited 0 and listed 22 proof steps.
- Python compile check: `compileall` exited 0; a separate AST parse checked 97 Python files with 0 errors.
- Direct ASR baseline checks passed: simulator/live mode selection was correct; simulator output carried a warning; the 25 MB limit, malformed payload rejection and oversized payload rejection behaved as specified.
- Full pytest suites were not executable because the managed Python runtime had no project dependencies and PyPI access was blocked; logged as B-009.
- Prerequisite check: system Chrome exists; Playwright browser cache and local axe-core are absent; Flutter, Dart, Docker and Terraform are unavailable; `tests/e2e/test_versioned_publish.py` is absent.
- Static integration findings: `QA_CHROMIUM_CHANNEL` is referenced only in plan/tracking documents, not runtime code; layout does not issue `X-Storefront-Version`; QA/publish still resolve seed fixtures rather than generated versions.
- Proof drift confirmed: seven proof targets in `docs/proofs.json` point to absent tests; logged as B-010.
- GitHub branch verification and remote tracking could not be completed from the sandbox; logged as B-011.
- Updated `SID-01`, `AAY-01`, `DHI-01` and `SAR-01` in `PROGRESS_TRACKER.md` to `IN PROGRESS` with measured evidence; no task is marked complete.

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
