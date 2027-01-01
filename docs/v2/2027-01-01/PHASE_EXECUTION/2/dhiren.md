# Phase 2 · Dhiren · Merchant information

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-2) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Preserve unrelated warnings when correcting a single amount.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-03, STAB-04, STAB-05, STAB-06, STAB-07 from the perspective of client and layout. Send discrepancies and a reproducible case to the owner.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Trace original input → transcript → spec → Flutter draft → visible HTML → JSON-LD → verified revision → published or stubbed bytes. Preserve each expected fact and its association at every applicable stage. Any fabricated amount or contact is a release blocker.
