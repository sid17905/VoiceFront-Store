# Phase 10 · Dhiren · Comparative study

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-10) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Evaluate selection consistency, ties and template fallback.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **CMP-06** · Requires CMP-05, STAB-07. Build deterministic combination selection. Test conflicting anchors, tied scores, missing metadata, no valid combination and default fallback.
- **INT-06** · Requires INT-05, CMP-06. Compare exhaustive search on small catalogs with a bounded beam. Reject broken anchors early. Record lost best matches, latency and fallback rate.
- **INT-07** · Requires INT-04. Check visual duplication offline using fixed screenshots and human labels. Compare with structural grouping alone.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Record human approval or keep templates enabled. Any activation requires rollback evidence and fresh rendering, QA and publishing checks.
