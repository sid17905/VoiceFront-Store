# Phase 4 · Dhiren · Flutter reliability and usability

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-4) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Save, restart, reopen and correct a draft. Check revision isolation.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-12** · Requires STAB-07, STAB-11. Create, edit, save, close, reopen and generate. Verify every editable field and locale. Include blank drafts, long Unicode names, large catalogs, decimal prices, duplicates, nested edits and cancel. Saving an incomplete draft must preserve remaining issues.
- **STAB-13** · Requires STAB-12. Use disposable workspaces to simulate absent, empty, malformed and older JSON, missing fields, interrupted writes, unavailable directories, insufficient space, rapid saves and restart during save. Preserve recoverable data and show unsaved state.
- **STAB-14** · Requires STAB-13. Check the version scenarios below. Confirm preview, QA report, ID, HTML, locale, publication status and history stay associated. Verify independent older versions.
- **STAB-15** · Requires STAB-14. Exercise connection loss, malformed service replies, interrupted publication, repeated taps, navigation away, backgrounding, stale asynchronous responses and restart. A retry must act on the intended version.
- **STAB-16** · Requires STAB-15. Review narrow and landscape displays, large text, English/Hindi/Marathi clipping, tap targets, labels, focus, screen readers, contrast, dark mode, empty states, loading feedback and recovery messages.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · A merchant can pause, resume, correct and complete a draft without losing facts or publishing a stale version.
