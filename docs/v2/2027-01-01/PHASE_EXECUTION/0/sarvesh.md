# Phase 0 · Sarvesh · Carry-forward

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-0) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Repeat the SAR-10 release path on the revised client and refresh SAR-11 and SAR-12.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Independent review

Review AAY-03, AAY-04, AAY-05, AAY-06, AAY-07, AAY-08, AAY-09, AAY-10, DHI-06, DHI-07, DHI-08, DHI-09, DHI-10, AAY-11, DHI-11, AAY-12, DHI-12 from the perspective of qa, repair and publishing. Send discrepancies and a reproducible case to the owner.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Integrate outstanding client work, rerun dependent checks and record remaining external limits. See the dependency tracker.
