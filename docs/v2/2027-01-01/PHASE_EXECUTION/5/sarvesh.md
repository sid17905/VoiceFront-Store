# Phase 5 · Sarvesh · Rendering and verified repair

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-5) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Audit rule coverage, manual outcomes and SQLite patch reuse.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-19** · Requires STAB-18. For each of 19 active rules record ID, purpose, severity, known violating fixture, clean fixture, false-positive case, manual or automatic outcome, before/after and re-audit. Keep D-19 separate from full WCAG assessment.
- **STAB-21** · Requires STAB-20. Verify SQLite first occurrence, repeat, confirmed reuse, unsupported or stale patch, locking, corruption, unavailability, restart and separate merchants. Record actual reuse counts and timings.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Every supported default render preserves merchant facts. The optional component path remains off until its own comparison passes. Contrast and heading semantics requiring manual attention stay visible.
