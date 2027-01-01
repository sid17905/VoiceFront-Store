# Phase 5 · Dhiren · Rendering and verified repair

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-5) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Review narrow screens and missing anchor targets across both modes.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-17** · Requires STAB-16. Proposed matrix of five categories × three languages × two rendering modes × five widths × four content profiles = 600 combinations. Use 320, 375, 414, 768 and 1440 pixels. Cover minimal, typical, long/large and missing-optional profiles. Separate default acceptance from opt-in experimental failures.
- **STAB-18** · Requires STAB-17. Compare screenshots and DOM. Inspect overflow, overlap, headings, visibility, images, anchors, contact actions, product identities, empty sections, contrast, locale, metadata, prices and JSON-LD. Include keyboard, zoom and screen-reader review.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Every supported default render preserves merchant facts. The optional component path remains off until its own comparison passes. Contrast and heading semantics requiring manual attention stay visible.
