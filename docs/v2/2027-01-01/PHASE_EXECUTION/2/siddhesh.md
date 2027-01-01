# Phase 2 · Siddhesh · Merchant information

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-2) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Calculate false positives and omissions from a frozen holdout.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-07** · Requires STAB-06. Freeze evaluation partitions. Score field precision, recall, F1, exact catalog, price associations, category, contact, unsupported facts, omissions and appropriate abstention by locale and actual execution mode.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Trace original input → transcript → spec → Flutter draft → visible HTML → JSON-LD → verified revision → published or stubbed bytes. Preserve each expected fact and its association at every applicable stage. Any fabricated amount or contact is a release blocker.
