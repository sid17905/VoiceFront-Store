# Phase 9 · Sarvesh · Pattern library

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-9) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Measure cache reuse and review duplicates against screenshots.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **CMP-05** · Requires CMP-04. Deduplicate and author distinct patterns. Validate locale, anchor and optional-data contracts and reviewer provenance.
- **INT-02** · Requires INT-01, CMP-02. Benchmark bounded asynchronous batches, per-site limits and conditional cache refresh. Use a browser pool only for dynamic pages. Check unchanged and modified sources.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Only reviewed patterns with valid provenance, local anchors and independent labels enter the comparison.
