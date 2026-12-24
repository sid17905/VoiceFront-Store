# Daily Execution Sheet — Sarvesh

**Friday, 1 January 2027**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-08` — Compose build/runtime and container hardening checks  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Harden security, infrastructure and documentation before the calendar boundary.

## Daily Objective

Verify all five services are represented and containers meet the required runtime hardening.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 1 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-08` |
| Task title | Compose build/runtime and container hardening checks |
| Module | M10 Infrastructure |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.

1. Run docker compose config.
2. Check each service port, env, volume and health check.
3. Inspect Dockerfile user/workdir/dependencies.
4. Run build or start if daemon is available; otherwise log blocker.

## Exact Relevant File Paths

- `infra/docker/docker-compose.dev.yml`
- `services/asr-service/Dockerfile`
- `services/nlp-service/Dockerfile`
- `services/layout-service/Dockerfile`
- `services/qa-service/Dockerfile`
- `services/publish-service/Dockerfile`

## Functions and Modules Involved

- `Docker Compose service graph`
- `Health checks`
- `Shared volume mounts`

## Dependencies

- SID-04
- SID-06

## Potential Failures to Check Before Starting

- Docker daemon unavailable
- Container writes to read-only bundle mount
- Health check path/port mismatch
- QA browser libraries missing in image

## Integration Requirements

Supplies infrastructure evidence to SID-11.

SAR-09 validates Terraform and deployment configuration.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-08` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M10 Infrastructure. Title: Compose build/runtime and container hardening checks.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: infra/docker/docker-compose.dev.yml, services/asr-service/Dockerfile, services/nlp-service/Dockerfile, services/layout-service/Dockerfile, services/qa-service/Dockerfile, services/publish-service/Dockerfile.
Relevant functions/modules: Docker Compose service graph, Health checks, Shared volume mounts.

Implement the following:
1. Run docker compose config.
2. Check each service port, env, volume and health check.
3. Inspect Dockerfile user/workdir/dependencies.
4. Run build or start if daemon is available; otherwise log blocker.

Expected behavior: Verify all five services are represented and containers meet the required runtime hardening. Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Docker daemon unavailable
- Container writes to read-only bundle mount
- Health check path/port mismatch
- QA browser libraries missing in image

Testing requirements:
- docker compose -f infra/docker/docker-compose.dev.yml config
- docker compose build when available
- Service health checks when runnable

Acceptance criteria:
- Five services and ports match invariants
- Shared bundle volumes align with env paths
- Non-root runtime is verified
- Docker unavailability is recorded honestly

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-08` owned by Sarvesh.
Title: Compose build/runtime and container hardening checks (module M10 Infrastructure).

Inspect the implementation in these files:
- infra/docker/docker-compose.dev.yml
- services/asr-service/Dockerfile
- services/nlp-service/Dockerfile
- services/layout-service/Dockerfile
- services/qa-service/Dockerfile
- services/publish-service/Dockerfile

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- docker compose -f infra/docker/docker-compose.dev.yml config
- docker compose build when available
- Service health checks when runnable

Acceptance criteria to verify:
- Five services and ports match invariants
- Shared bundle volumes align with env paths
- Non-root runtime is verified
- Docker unavailability is recorded honestly

Failure modes to probe:
- Docker daemon unavailable
- Container writes to read-only bundle mount
- Health check path/port mismatch
- QA browser libraries missing in image

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Compose/container verification report
- Runtime blockers

## Acceptance Criteria

- Five services and ports match invariants
- Shared bundle volumes align with env paths
- Non-root runtime is verified
- Docker unavailability is recorded honestly

## Testing Requirements

- docker compose -f infra/docker/docker-compose.dev.yml config
- docker compose build when available
- Service health checks when runnable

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
