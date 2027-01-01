# Phase 10 · Siddhesh · Comparative study

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-10) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Compare merchant outcomes and record the decision to activate or defer.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **CMP-08** · Requires CMP-07, usability evidence. Review whether merchant outcomes improved. Keep disabled if evidence is inconclusive. After approval, repeat affected release checks and demonstrate rollback to the default setting.
- **INT-09** · Requires INT-08, CMP-07. Run blinded holdout tasks on all three generation modes. Compare latency, accessibility, merchant success and design variety before CMP-08.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Record human approval or keep templates enabled. Any activation requires rollback evidence and fresh rendering, QA and publishing checks.
