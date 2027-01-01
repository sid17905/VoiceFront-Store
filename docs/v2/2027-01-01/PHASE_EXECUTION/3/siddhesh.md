# Phase 3 · Siddhesh · Speech and localization

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-3) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Compare retry timing to client cancellation and flag duplicate submissions.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-11** · Requires STAB-09, STAB-10. Record service and client timeouts, provider retry duration, cancellation and duplicate-submit handling. Verify stable recovery. Reconcile actual limits against the documented 45-second ASR and 50-second client waits.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · The team can show which languages work on which devices and modes, where accuracy is unknown and how a failed recording returns to an editable state.
