# Daily Execution Sheet — Sarvesh

**Thursday, 31 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** QA, Repair, Publishing and Infrastructure Engineer  
**Task:** `SAR-07` — Browser QA report and controlled publish smoke evidence  
**Priority / effort / status:** P0 / 7h / NOT STARTED

> Daily note: Second integration checkpoint; collect evidence before calendar-boundary dates.

## Daily Objective

Produce a reproducible browser QA result and either run a human-approved AWS smoke test or document why stub-only evidence is used.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 31 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-07` |
| Task title | Browser QA report and controlled publish smoke evidence |
| Module | M05/M06/M09 |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run browser matrix and publish/repair E2E using the approved browser channel; if human-provided AWS credentials and bucket are available, execute one controlled publish and verify URL/bytes; otherwise run stub AWS and log blocker.

1. Run real-browser matrix.
2. Run versioned publish/repair E2E.
3. If approved, run live smoke and compare uploaded bytes.
4. Record exact results and remaining blockers.

## Exact Relevant File Paths

- `tests/e2e/test_versioned_publish.py`
- `services/qa-service/core/detect_engine.py`
- `services/publish-service/core/s3_uploader.py`
- `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`

## Functions and Modules Involved

- `detect_violations()`
- `publish_storefront()`
- `browser matrix test`

## Dependencies

- SAR-02
- SAR-04
- SAR-06
- DHI-04

## Potential Failures to Check Before Starting

- No network for external fixture image
- No AWS credentials/approval
- Chrome channel unavailable
- CloudFront invalidation polling timeout

## Integration Requirements

M2/M3 QA and publish checkpoint.

SID-10 uses evidence for hardening; SAR-11 uses it for staging decision.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-07` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06/M09. Title: Browser QA report and controlled publish smoke evidence.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: tests/e2e/test_versioned_publish.py, services/qa-service/core/detect_engine.py, services/publish-service/core/s3_uploader.py, VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md.
Relevant functions/modules: detect_violations(), publish_storefront(), browser matrix test.

Implement the following:
1. Run real-browser matrix.
2. Run versioned publish/repair E2E.
3. If approved, run live smoke and compare uploaded bytes.
4. Record exact results and remaining blockers.

Expected behavior: Produce a reproducible browser QA result and either run a human-approved AWS smoke test or document why stub-only evidence is used. Run browser matrix and publish/repair E2E using the approved browser channel; if human-provided AWS credentials and bucket are available, execute one controlled publish and verify URL/bytes; otherwise run stub AWS and log blocker.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- No network for external fixture image
- No AWS credentials/approval
- Chrome channel unavailable
- CloudFront invalidation polling timeout

Testing requirements:
- RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q

Acceptance criteria:
- Browser results identify browser/runtime and mode
- No unverified live AWS claim
- Any offline timeout failure is documented

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-07` owned by Sarvesh.
Title: Browser QA report and controlled publish smoke evidence (module M05/M06/M09).

Inspect the implementation in these files:
- tests/e2e/test_versioned_publish.py
- services/qa-service/core/detect_engine.py
- services/publish-service/core/s3_uploader.py
- VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run browser matrix and publish/repair E2E using the approved browser channel; if human-provided AWS credentials and bucket are available, execute one controlled publish and verify URL/bytes; otherwise run stub AWS and log blocker.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q

Acceptance criteria to verify:
- Browser results identify browser/runtime and mode
- No unverified live AWS claim
- Any offline timeout failure is documented

Failure modes to probe:
- No network for external fixture image
- No AWS credentials/approval
- Chrome channel unavailable
- CloudFront invalidation polling timeout

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Browser QA report
- Publish smoke evidence or AWS blocker
- Updated progress/blocker logs

## Acceptance Criteria

- Browser results identify browser/runtime and mode
- No unverified live AWS claim
- Any offline timeout failure is documented

## Testing Requirements

- RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q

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
