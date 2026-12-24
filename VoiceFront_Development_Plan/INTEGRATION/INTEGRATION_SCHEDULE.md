# Integration Schedule

**Integration Lead:** Siddhesh  
**Planning start:** Thursday, 24 December 2026  
**Integration model:** Incremental, evidence-based, one merge owner per shared file.

## Integration Principles

- Every service remains independently deployable; cross-service calls are HTTP only.
- Shared schema `packages/schemas/entity_types.py` and shared utilities are owned by Siddhesh.
- A task cannot be integrated until its own tests and Astra validation pass, or a specific blocker is recorded.
- Layout produces a stored immutable version; QA audits that version; publish re-audits and uploads only the same passing artifact.
- Shared-file edits require an explicit handoff, merge order and one accountable merge owner.

## Checkpoints

| Checkpoint | Date | Required evidence | Decision owner |
|---|---|---|---|
| IC-0 Baseline | 24 Dec 2026 | Root/service test counts, dirty-tree classification, blockers | Siddhesh |
| IC-1 Core contracts | 28 Dec 2026 | API contract check, schema drift, health checks, version lifecycle | Siddhesh |
| IC-2 End-to-end core | 31 Dec 2026 | Text/voice handoff, QA/repair/publish gate, failure propagation | Siddhesh + Sarvesh |
| IC-3 Hardening | 2 Jan 2027 | Browser/security/CI/config checks, API/environment docs | Siddhesh + Sarvesh |
| IC-4 Release candidate | 5 Jan 2027 | Carried defects resolved, metrics, staging decision, runbook | Siddhesh |
| IC-5 Final sign-off | 6 Jan 2027 | Final regression, rehearsal, acceptance report | Siddhesh |

## Version Lifecycle

1. `POST /v1/layout/generate` renders HTML and stores a generated UUID bundle.
2. The response carries `X-Storefront-Version: <uuid>`.
3. `POST /v1/qa/run` loads that stored version, audits it and, when a confirmed repair exists, stores a separate repaired UUID bundle and returns its header.
4. `POST /v1/publish` loads the requested stored version, calls QA again with `auto_repair=false`, and uploads only if the fresh audit passes.
5. Published object key: `storefronts/<version_id>/index.html`; public URL matches that key.

## Merge Procedure

1. Owner reports modified files, task ID, tests and remaining failures.
2. Integration Lead checks overlap with in-progress tasks.
3. If one owner is involved, merge/commit after normal review.
4. If multiple owners need one file, the Integration Lead defines the first change, second change and merge validation command.
5. Re-run affected service tests plus root integration/security tests.
6. Update `TRACKING/PROGRESS_TRACKER.md` and `TRACKING/CHANGE_LOG.md`.

## Required Handoff Content

- Task ID and owner.
- Files changed and purpose.
- API/header/version effects.
- Commands executed and results.
- Known failures or findings.
- Dependent task IDs and next required action.
