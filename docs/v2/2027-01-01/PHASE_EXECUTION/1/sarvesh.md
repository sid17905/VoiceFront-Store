# Phase 1 · Sarvesh · Baseline and proof integrity

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-1) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Check browser and container prerequisites independently.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-01, STAB-02 from the perspective of qa, repair and publishing. Send discrepancies and a reproducible case to the owner.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · A reviewer can identify every suite, environment and exception supporting the candidate. Verification tooling changes need their own authorized scope.
