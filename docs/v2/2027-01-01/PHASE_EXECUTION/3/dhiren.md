# Phase 3 · Dhiren · Speech and localization

[My phases](../../INDIVIDUAL_PLANS/dhiren.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-3) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Client and layout** · Review `voicefront and services/layout-service` within the authorized scope.

Record Android recovery from denied permissions or network loss.

## Independent preparation

Saved drafts, static response examples and seed storefronts provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-10** · Requires STAB-07, rechecked DHI-05. Test Android emulator and physical device. Exercise first permission, denial, permanent denial, silence, interruption, backgrounding, unsupported platform, lost network, ASR failure and text recovery. Keep merchant edits intact.

## Handoff to Sarvesh

Run `python -m pytest tests/layout -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · The team can show which languages work on which devices and modes, where accuracy is unknown and how a failed recording returns to an editable state.
