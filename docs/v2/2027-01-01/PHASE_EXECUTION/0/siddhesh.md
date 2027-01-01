# Phase 0 · Siddhesh · Carry-forward

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-0) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Recheck the voice handoff and SID-09 through SID-12 after the dependent client changes.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review AAY-03, AAY-04, AAY-05, AAY-06, AAY-07, AAY-08, AAY-09, AAY-10, DHI-06, DHI-07, DHI-08, DHI-09, DHI-10, AAY-11, DHI-11, AAY-12, DHI-12 from the perspective of integration and release. Send discrepancies and a reproducible case to the owner.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Integrate outstanding client work, rerun dependent checks and record remaining external limits. See the dependency tracker.
