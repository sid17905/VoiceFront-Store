# Daily Execution Sheet — Siddhesh

**Monday, 28 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Architecture, Contracts, Security, Integration and Release Lead  
**Task:** `SID-04` — Artifact lifecycle and integrated service health checkpoint  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Saturday integration and verification day.

## Daily Objective

Verify the layout-to-QA-to-publish version lifecycle and start all five services in one integration increment.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 28 December 2026 |
| Team member | Siddhesh |
| Technical track | Architecture, Contracts, Security, Integration and Release Lead |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SID-04` |
| Task title | Artifact lifecycle and integrated service health checkpoint |
| Module | M01/M09 Integration |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Document the generated/repaired bundle directories and version headers; start Compose or isolated service processes; verify health endpoints and a text pipeline using offline fallback.

1. Confirm layout writes immutable HTML and returns a UUID version.
2. Confirm QA reads generated bundles and stores repaired revisions separately.
3. Confirm publish loads the exact stored version and performs fresh QA.
4. Start services, check /health and record integration evidence.

## Exact Relevant File Paths

- `packages/common_utils/bundles.py`
- `services/layout-service/main.py`
- `services/qa-service/main.py`
- `services/publish-service/main.py`
- `infra/docker/docker-compose.dev.yml`
- `VoiceFront_Development_Plan/INTEGRATION/DEPENDENCY_TRACKER.md`

## Functions and Modules Involved

- `store_bundle()`
- `load_bundle()`
- `create_app()`
- `X-Storefront-Version`

## Dependencies

- SID-01
- SID-02

## Potential Failures to Check Before Starting

- Shared volume paths differ across services
- Docker daemon is unavailable
- A stale bundle shadows a repaired bundle
- Compose cannot start due missing environment variables

## Integration Requirements

M1 checkpoint; aligns version handling for Sarvesh and Dhiren.

Aayush, Dhiren and Sarvesh continue on the verified version contract.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SID-04` in repository `F:\VoiceFront-Store`.
Owner: Siddhesh. Module: M01/M09 Integration. Title: Artifact lifecycle and integrated service health checkpoint.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: packages/common_utils/bundles.py, services/layout-service/main.py, services/qa-service/main.py, services/publish-service/main.py, infra/docker/docker-compose.dev.yml, VoiceFront_Development_Plan/INTEGRATION/DEPENDENCY_TRACKER.md.
Relevant functions/modules: store_bundle(), load_bundle(), create_app(), X-Storefront-Version.

Implement the following:
1. Confirm layout writes immutable HTML and returns a UUID version.
2. Confirm QA reads generated bundles and stores repaired revisions separately.
3. Confirm publish loads the exact stored version and performs fresh QA.
4. Start services, check /health and record integration evidence.

Expected behavior: Verify the layout-to-QA-to-publish version lifecycle and start all five services in one integration increment. Document the generated/repaired bundle directories and version headers; start Compose or isolated service processes; verify health endpoints and a text pipeline using offline fallback.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Shared volume paths differ across services
- Docker daemon is unavailable
- A stale bundle shadows a repaired bundle
- Compose cannot start due missing environment variables

Testing requirements:
- docker compose -f infra/docker/docker-compose.dev.yml config
- GET /health on ports 8001-8005
- Offline text pipeline smoke test

Acceptance criteria:
- All five health endpoints respond
- Version headers and bundle paths agree
- No service imports another service directly
- M1 evidence is recorded

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SID-04` owned by Siddhesh.
Title: Artifact lifecycle and integrated service health checkpoint (module M01/M09 Integration).

Inspect the implementation in these files:
- packages/common_utils/bundles.py
- services/layout-service/main.py
- services/qa-service/main.py
- services/publish-service/main.py
- infra/docker/docker-compose.dev.yml
- VoiceFront_Development_Plan/INTEGRATION/DEPENDENCY_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Document the generated/repaired bundle directories and version headers; start Compose or isolated service processes; verify health endpoints and a text pipeline using offline fallback.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- docker compose -f infra/docker/docker-compose.dev.yml config
- GET /health on ports 8001-8005
- Offline text pipeline smoke test

Acceptance criteria to verify:
- All five health endpoints respond
- Version headers and bundle paths agree
- No service imports another service directly
- M1 evidence is recorded

Failure modes to probe:
- Shared volume paths differ across services
- Docker daemon is unavailable
- A stale bundle shadows a repaired bundle
- Compose cannot start due missing environment variables

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Lifecycle diagram in plan docs
- Health-check evidence
- M1 integration checkpoint report

## Acceptance Criteria

- All five health endpoints respond
- Version headers and bundle paths agree
- No service imports another service directly
- M1 evidence is recorded

## Testing Requirements

- docker compose -f infra/docker/docker-compose.dev.yml config
- GET /health on ports 8001-8005
- Offline text pipeline smoke test

## End-of-Day Reporting Format

Submit this report at end of day:

- Completed tasks with task IDs and evidence:
- Incomplete tasks with reason and remaining work:
- Modified/added files:
- Tests executed and exact results:
- Commit or change reference, if available:
- Actual failures encountered:
- New findings or decisions needed:
- Blockers and affected tasks/owners:
- Carry-forward task IDs and proposed revised date:
- Next-day requirements and handoff notes:
