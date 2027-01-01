# Phase 8 · Aayush · Freeze and acceptance

[My phases](../../INDIVIDUAL_PLANS/aayush.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-8) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Merchant input and language quality** · Review `services/asr-service and services/nlp-service` within the authorized scope.

Recheck the pricing cases and supply measured voice limitations.

## Independent preparation

Annotated transcripts and expected catalogs provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-31, STAB-32, STAB-33 from the perspective of merchant input and language quality. Send discrepancies and a reproducible case to the owner.

## Handoff to Dhiren

Run `python -m pytest services/nlp-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · The frozen revision has independent evidence, both rehearsals, a decision by environment and named owners for each open limitation.
