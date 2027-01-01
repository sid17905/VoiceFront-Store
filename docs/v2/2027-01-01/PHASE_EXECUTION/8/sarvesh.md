# Phase 8 · Sarvesh · Freeze and acceptance

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-8) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Verify the published artifact and prepare recovery instructions.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-31, STAB-32, STAB-33 from the perspective of qa, repair and publishing. Send discrepancies and a reproducible case to the owner.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · The frozen revision has independent evidence, both rehearsals, a decision by environment and named owners for each open limitation.
