# Phase 6 · Siddhesh · Publishing and deployment

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-6) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Coordinate ingress decisions and rollback evidence for each environment.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-25** · Requires STAB-23, STAB-24 for live release. Record HTTPS, operator key handling, log redaction, request IDs, limits, approved ingress, B-015 decision, backup, recovery, failure notification and responsible operator.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Record a separate outcome for stubbed, container and live delivery. A blocked live exercise prevents a claim of staging readiness. The offline track can still collect its own evidence.
