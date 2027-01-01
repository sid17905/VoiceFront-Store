# Phase 4 · Siddhesh · Flutter reliability and usability

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-4) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Trace the draft through each service response and check stale replies.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review STAB-12, STAB-13, STAB-14, STAB-15, STAB-16 from the perspective of integration and release. Send discrepancies and a reproducible case to the owner.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · A merchant can pause, resume, correct and complete a draft without losing facts or publishing a stale version.
