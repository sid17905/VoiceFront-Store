# Phase 1 · Aayush · Baseline and proof integrity

[My phases](../../INDIVIDUAL_PLANS/aayush.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-1) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Merchant input and language quality** · Review `services/asr-service and services/nlp-service` within the authorized scope.

Document the mode and provenance of the evaluation sets.

## Independent preparation

Annotated transcripts and expected catalogs provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-01, STAB-02 from the perspective of merchant input and language quality. Send discrepancies and a reproducible case to the owner.

## Handoff to Dhiren

Run `python -m pytest services/nlp-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · A reviewer can identify every suite, environment and exception supporting the candidate. Verification tooling changes need their own authorized scope.
