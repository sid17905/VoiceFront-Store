# Phase 7 · Siddhesh · Journeys, reliability and usability

[My phases](../../INDIVIDUAL_PLANS/siddhesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-7) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Integration and release** · Review `packages and tests/contract and tests/e2e` within the authorized scope.

Join service timings and run the end-to-end failure checklist.

## Independent preparation

Pinned schemas, contract examples and the previous release report provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-26** · Requires STAB-25. Run the 15 seed journeys below and repeat each with the other input method for 30 combinations. Trace every version and compare merchant facts through delivery. Mark simulated publication and unavailable speech explicitly.
- **STAB-27** · Requires STAB-26. Replay service failures. ASR permits retry or typing. NLP requests corrections. Layout preserves the draft. QA failure/unavailability blocks publication. Failed repair preserves the original. Publication failure preserves the version. Storage failure indicates unsaved state. Restart recovers the available workspace.
- **STAB-28** · Requires STAB-26. Measure startup, capture/upload, ASR, NLP, rendering, browser startup, QA, repair, re-audit, publication, CDN availability and complete elapsed time. Separate user review and system time. Record sample counts, modes, cold/warm, median, p95 where meaningful, maximum, failures and raw timing source.

## Handoff to Aayush

Run `python -m pytest tests/contract -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Publish measured outcomes beside the original goals. The 30-day pilot is a subsequent observation window outside the engineering estimate.
