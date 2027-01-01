# Phase 0 · Dhiren · Carry-forward

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-0) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Check origin/Dhiren including 15cadb5 before scheduling missing work. Inventory DHI-06 through DHI-12.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **DHI-06** · Requires AAY-03, AAY-06, DHI-02. Reproduce BUG-005. Verify localized validation, required fields and nested edits.
- **DHI-07** · Requires SID-04, SAR-04, DHI-02. Verify repair revisions, fresh QA, preview, publication gating, save and reload. Repeat with DHI-06 integrated.
- **DHI-08** · Requires SID-08, SID-05, DHI-02. Verify configuration, error messages, operator key workflow and Maps scope.
- **DHI-09** · Requires DHI-06, DHI-07. Check accessibility, language, font scaling and usability. Record concrete findings.
- **DHI-10** · Requires DHI-05, DHI-07, SID-10. Repeat SID-10 after DHI-07. Verify build, platform claims, Android voice and client regression.
- **DHI-11** · Requires DHI-08, DHI-09, DHI-10. Resolve carried client/layout defects and verify the exact candidate.
- **DHI-12** · Requires DHI-11, SID-11, AAY-11, SAR-11. Final device, layout, preview, correction and recovery rehearsal.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Integrate outstanding client work, rerun dependent checks and record remaining external limits. See the dependency tracker.
