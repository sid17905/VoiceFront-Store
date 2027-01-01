# Phase 6 · Sarvesh · Publishing and deployment

[My phases](../../INDIVIDUAL_PLANS/sarvesh.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-6) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**QA, repair and publishing** · Review `services/qa-service and services/publish-service` within the authorized scope.

Compare audited bytes to the stub upload and list human staging prerequisites.

## Independent preparation

Seed bundles, clean and failing pages and stubbed AWS provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-22** · Requires STAB-21, B-014. Build and start all five images on an approved Docker host. Check fixed ports, health, non-root operation, shared generated/repaired volumes, SQLite persistence, restarts and missing configuration. Confirm browser availability for each claimed runtime.
- **STAB-23** · Requires STAB-21, STAB-22 for container evidence. Verify passing, failing and unavailable QA, missing bundles, absent config, operator authorization, failed upload, invalidation timeout, repeat operation and repaired revision selection. Check exact audited bytes and successful completion before displaying success.
- **STAB-24** · Requires STAB-22, STAB-23, B-006, B-016. Human staging owner reviews Terraform formatting, validation and plan, approved configuration, publication, retrieval and rollback. Compare downloaded content with the audited bundle at `/storefronts/{version_id}/index.html`. No agent cloud mutation.

## Handoff to Siddhesh

Run `python -m pytest services/publish-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Record a separate outcome for stubbed, container and live delivery. A blocked live exercise prevents a claim of staging readiness. The offline track can still collect its own evidence.
