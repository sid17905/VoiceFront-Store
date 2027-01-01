# Phase 6 · Dhiren · Publishing and deployment

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-6) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Trace the publish button and recovery for a missing bundle.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-22, STAB-23, STAB-24, STAB-25 from the perspective of client and layout. Send discrepancies and a reproducible case to the owner.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Record a separate outcome for stubbed, container and live delivery. A blocked live exercise prevents a claim of staging readiness. The offline track can still collect its own evidence.
