# Phase 9 · Dhiren · Pattern library

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-9) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Author original patterns and compare DOM features with annotations.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **CMP-02** · Requires CMP-01. Resolve review/schema conflicts below. Demonstrate that invalid, unreviewed and duplicate candidates cannot enter selection. Preserve historical evidence.
- **CMP-03** · Requires CMP-02. Capture permitted fixtures offline. Prove repeatability, cache hits, browser fallback and rejection of unusable snapshots.
- **CMP-04** · Requires CMP-03. Label candidate regions, measure responsive structure and compare to reviewer annotations. Report precision and recall per role.
- **CMP-05** · Requires CMP-04. Deduplicate and author distinct patterns. Validate locale, anchor and optional-data contracts and reviewer provenance.
- **INT-03** · Requires INT-02, CMP-03. Compare BeautifulSoup and selectolax on the same HTML. Inspect geometry with Playwright and CSS with tinycss2 where needed. Report extraction time and role accuracy.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Only reviewed patterns with valid provenance, local anchors and independent labels enter the comparison.
