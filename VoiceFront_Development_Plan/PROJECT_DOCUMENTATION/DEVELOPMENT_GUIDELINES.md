# Development Guidelines

## Mandatory Before Editing

1. Read `docs/INVARIANTS.md` and `docs/DECISIONS.md`.
2. Read the assigned daily sheet, task ID, dependencies and previous-day report.
3. Inspect the actual current source and tests; do not assume the abstract or old `IMPLEMENTATION_COMPLETE.md` is accurate.
4. Confirm file ownership in `MASTER_DAY_BY_DAY_PLAN.md`. Do not edit another owner's file without an explicit handoff from Siddhesh.

## Architecture and Security Constraints

- Keep the five-service split, fixed ports 8001-8005 and fixed `/v1/...` routes.
- Do not import one service from another; use HTTP.
- Treat `packages/schemas/entity_types.py` as the schema source of truth.
- Route all Groq access through `packages/common_utils/groq_client.py`.
- Preserve Jinja autoescaping, JSON-LD escaping, safe version IDs, SSRF guards, body caps, rate limits and non-root containers.
- Never weaken or skip tests, edit fixtures to pass, commit secrets, echo `.env`, run `terraform apply` or push without authorization.
- Never print stack traces or raw upstream errors to clients.

## Coding Workflow

1. Use the day's DeepSeek prompt only after reviewing current files and uncommitted changes.
2. Make the smallest change that satisfies the task and acceptance criteria.
3. Add/update focused tests for changed behavior and failure paths.
4. Run the task's tests first, then the affected service suite, then relevant root integration/security tests.
5. Run the Astra validation prompt and address FAIL findings before marking complete.
6. Record modified files, commands, results, failures, findings and handoff notes.

## Test Execution Rules

- Run each Python service suite from inside its service directory because every service has a `core` module.
- If `%TEMP%` is not writable, set `TEMP` and `TMP` to a workspace `.tmp` directory before pytest.
- Browser tests require an explicit Playwright/Chrome configuration; report the selected browser and axe-core path.
- Record skipped/blocked tests with reason. Do not report a skipped test as passed.
- Never quote a target (WER, F1, latency, WCAG) as a measured result.

## Shared-File Merge Strategy

- The Integration Lead defines merge order for shared files.
- If changes overlap, the first owner completes and validates; the second owner rebases/reapplies after handoff.
- Re-run both owners' affected tests after the merge.
- Record the merge in `TRACKING/CHANGE_LOG.md`.

## End-of-Day Reporting

Every owner reports: completed tasks, incomplete tasks, modified files, tests/results, commit/change reference, actual failures, new findings/decisions, blockers, carry-forward IDs/dates and next-day handoff.

## Carry-Forward Discipline

- Preserve original task ID, original status and evidence.
- Explain reason and remaining work.
- Recalculate dependencies and assign a revised target date.
- Update master, individual and daily plans together.
- Notify affected owners.
