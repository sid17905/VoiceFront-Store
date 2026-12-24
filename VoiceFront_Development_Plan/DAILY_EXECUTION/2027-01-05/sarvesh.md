# Daily Execution Sheet — Sarvesh

**Tuesday, 5 January 2027**  
**Phase:** Phase 4 - Release Candidate and Staging  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-11` — Deployment runbook, staging decision and carried QA/publish fixes  
**Priority / effort / status:** P0 / 7h / NOT STARTED

> Daily note: Resolve carried defects and prepare the release candidate.

## Daily Objective

Prepare the release runbook, close prioritized QA/publish issues and document staging readiness.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 5 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 4 - Release Candidate and Staging |
| Task ID | `SAR-11` |
| Task title | Deployment runbook, staging decision and carried QA/publish fixes |
| Module | M10/M11 Release Candidate |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Write/update operational runbook, fix prioritized carry-forward defects in QA/publish/infra, rerun related tests and produce an environment/credential checklist for human-approved staging.

1. Review carried defects and choose release blockers.
2. Fix and test prioritized QA/publish/infra issues.
3. Write startup, health, build, deploy, rollback and credential checklist.
4. Record staging result or blocker.

## Exact Relevant File Paths

- `infra/terraform/README.md`
- `infra/docker/docker-compose.dev.yml`
- `services/qa-service`
- `services/publish-service`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Release candidate QA`
- `Staging checklist`
- `Rollback steps`

## Dependencies

- SAR-08
- SAR-09
- SAR-10

## Potential Failures to Check Before Starting

- Docker/terraform unavailable
- AWS actions need human approval
- Runbook drifts from Compose
- Late QA regression

## Integration Requirements

Release-candidate input for SID-11 and SID-12.

SAR-12 performs final QA and release sign-off support.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-11` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M10/M11 Release Candidate. Title: Deployment runbook, staging decision and carried QA/publish fixes.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: infra/terraform/README.md, infra/docker/docker-compose.dev.yml, services/qa-service, services/publish-service, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Release candidate QA, Staging checklist, Rollback steps.

Implement the following:
1. Review carried defects and choose release blockers.
2. Fix and test prioritized QA/publish/infra issues.
3. Write startup, health, build, deploy, rollback and credential checklist.
4. Record staging result or blocker.

Expected behavior: Prepare the release runbook, close prioritized QA/publish issues and document staging readiness. Write/update operational runbook, fix prioritized carry-forward defects in QA/publish/infra, rerun related tests and produce an environment/credential checklist for human-approved staging.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Docker/terraform unavailable
- AWS actions need human approval
- Runbook drifts from Compose
- Late QA regression

Testing requirements:
- QA service pytest
- Publish service pytest
- Compose config validation
- Terraform validation if available

Acceptance criteria:
- Runbook uses actual ports, env variables and paths
- No secret values are included
- Release blockers are explicit

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-11` owned by Sarvesh.
Title: Deployment runbook, staging decision and carried QA/publish fixes (module M10/M11 Release Candidate).

Inspect the implementation in these files:
- infra/terraform/README.md
- infra/docker/docker-compose.dev.yml
- services/qa-service
- services/publish-service
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Write/update operational runbook, fix prioritized carry-forward defects in QA/publish/infra, rerun related tests and produce an environment/credential checklist for human-approved staging.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Compose config validation
- Terraform validation if available

Acceptance criteria to verify:
- Runbook uses actual ports, env variables and paths
- No secret values are included
- Release blockers are explicit

Failure modes to probe:
- Docker/terraform unavailable
- AWS actions need human approval
- Runbook drifts from Compose
- Late QA regression

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Deployment/rollback runbook
- QA/publish release-candidate fixes
- Staging readiness statement

## Acceptance Criteria

- Runbook uses actual ports, env variables and paths
- No secret values are included
- Release blockers are explicit

## Testing Requirements

- QA service pytest
- Publish service pytest
- Compose config validation
- Terraform validation if available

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
