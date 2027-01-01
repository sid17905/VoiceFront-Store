# Phase 10 · Sarvesh · Comparative study

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-10) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Run blind comparisons on identical fixtures and summarize QA findings.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **CMP-07** · Requires CMP-06, STAB-21. Compare default, first-approved and ranked pages on identical merchant fixtures. Repeat QA, fact preservation, mobile and performance checks.
- **INT-08** · Requires INT-06, INT-07, STAB-21. Test ranking with and without prior aggregate QA outcomes. Exclude merchant data and holdout outcomes from tuning. Keep fresh QA mandatory.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Record human approval or keep templates enabled. Any activation requires rollback evidence and fresh rendering, QA and publishing checks.
