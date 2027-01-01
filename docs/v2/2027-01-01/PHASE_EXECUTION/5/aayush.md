# Phase 5 · Aayush · Rendering and verified repair

[My phases](../../INDIVIDUAL_PLANS/aayush.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-5) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Merchant input and language quality** · Review `services/asr-service and services/nlp-service` within the authorized scope.

Independently compare merchant facts before and after repair.

## Independent preparation

Annotated transcripts and expected catalogs provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-20** · Requires STAB-19. Compare business name, category, exact catalog, amounts, currency, contact, address, hours, language and intended links before and after repair. Reject fact-changing repairs and avoid storing unverified revisions.

## Handoff to Dhiren

Run `python -m pytest services/nlp-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Every supported default render preserves merchant facts. The optional component path remains off until its own comparison passes. Contrast and heading semantics requiring manual attention stay visible.
