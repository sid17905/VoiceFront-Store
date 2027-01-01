# Phase 8 · Siddhesh · Freeze and acceptance

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-8) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Freeze one candidate and collect independent sign-off by release scope.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-31** · Requires STAB-26–30. Triage all defects. Close confirmed fixes with regression evidence and independent review. Reopen any affected downstream check after a fix. Freeze the resulting commit.
- **STAB-32** · Requires STAB-31. Repeat required checks on that single commit. Separate skipped, unavailable, blocked and passed checks. Complete normal and backup rehearsals.
- **STAB-33** · Requires STAB-32. Assemble approved documentation, decision, team sign-off, academic tables, limitations, demonstration script, recovery guide and handoff.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · The frozen revision has independent evidence, both rehearsals, a decision by environment and named owners for each open limitation.
