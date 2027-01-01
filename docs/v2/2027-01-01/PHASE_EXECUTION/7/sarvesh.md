# Phase 7 · Sarvesh · Journeys, reliability and usability

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-7) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Observe browser cleanup and revision isolation on repeat runs.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-29** · Requires STAB-27, STAB-28. On an approved isolated system, exercise ordinary repeated and concurrent merchant workflows within configured limits. Observe memory, browser cleanup, temp storage, SQLite contention, version isolation, duplicate operations, restart recovery and capacity. Do not infer capacity beyond the measurements.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Publish measured outcomes beside the original goals. The 30-day pilot is a subsequent observation window outside the engineering estimate.
