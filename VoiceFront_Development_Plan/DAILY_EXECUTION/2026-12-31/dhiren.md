# Daily Execution Sheet — Dhiren

**Thursday, 31 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-07` — QA report, repair, preview and local-workspace lifecycle  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: Second integration checkpoint; collect evidence before calendar-boundary dates.

## Daily Objective

Verify that users can audit, repair, preview and publish only a passed version and that local history survives restarts.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 31 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `DHI-07` |
| Task title | QA report, repair, preview and local-workspace lifecycle |
| Module | M07 Flutter |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect QA report display, repaired revision insertion, publish gating, preview URL scheme and DraftStore atomic writes; fix version/report inconsistencies and test corrupted workspace handling.

1. Trace passed/failed/repaired QA semantics.
2. Verify publish is disabled unless passed.
3. Verify preview scheme guard.
4. Test save/reload and corrupt JSON handling; fix defects.

## Exact Relevant File Paths

- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/lib/screens/webview_screen.dart`
- `voicefront/lib/services/account_manager.dart`
- `voicefront/lib/widgets/storefront_result_card.dart`

## Functions and Modules Involved

- `_audit()`
- `_publish()`
- `_preview()`
- `DraftStore.load()`
- `DraftStore.save()`
- `StorefrontVersion.passed`

## Dependencies

- SID-04
- SAR-04
- DHI-02

## Potential Failures to Check Before Starting

- QA repaired version header missing
- Report attached to wrong version
- Publish button uses stale passed state
- Atomic rename fails on Windows/Android

## Integration Requirements

Critical for M2 publish gate and M3 browser flow.

SAR-07 confirms backend side of the same flow.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-07` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07 Flutter. Title: QA report, repair, preview and local-workspace lifecycle.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/lib/screens/chat_screen.dart, voicefront/lib/screens/webview_screen.dart, voicefront/lib/services/account_manager.dart, voicefront/lib/widgets/storefront_result_card.dart.
Relevant functions/modules: _audit(), _publish(), _preview(), DraftStore.load(), DraftStore.save(), StorefrontVersion.passed.

Implement the following:
1. Trace passed/failed/repaired QA semantics.
2. Verify publish is disabled unless passed.
3. Verify preview scheme guard.
4. Test save/reload and corrupt JSON handling; fix defects.

Expected behavior: Verify that users can audit, repair, preview and publish only a passed version and that local history survives restarts. Inspect QA report display, repaired revision insertion, publish gating, preview URL scheme and DraftStore atomic writes; fix version/report inconsistencies and test corrupted workspace handling.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- QA repaired version header missing
- Report attached to wrong version
- Publish button uses stale passed state
- Atomic rename fails on Windows/Android

Testing requirements:
- flutter test when available
- flutter analyze when available
- Manual/static lifecycle walkthrough

Acceptance criteria:
- Repaired revision receives its own version ID and report
- Publish cannot run for failed/unreviewed versions
- Local save errors are surfaced and do not crash

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-07` owned by Dhiren.
Title: QA report, repair, preview and local-workspace lifecycle (module M07 Flutter).

Inspect the implementation in these files:
- voicefront/lib/screens/chat_screen.dart
- voicefront/lib/screens/webview_screen.dart
- voicefront/lib/services/account_manager.dart
- voicefront/lib/widgets/storefront_result_card.dart

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect QA report display, repaired revision insertion, publish gating, preview URL scheme and DraftStore atomic writes; fix version/report inconsistencies and test corrupted workspace handling.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter test when available
- flutter analyze when available
- Manual/static lifecycle walkthrough

Acceptance criteria to verify:
- Repaired revision receives its own version ID and report
- Publish cannot run for failed/unreviewed versions
- Local save errors are surfaced and do not crash

Failure modes to probe:
- QA repaired version header missing
- Report attached to wrong version
- Publish button uses stale passed state
- Atomic rename fails on Windows/Android

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Verified QA/version client flow
- Persistence fixes
- Tests or manual evidence

## Acceptance Criteria

- Repaired revision receives its own version ID and report
- Publish cannot run for failed/unreviewed versions
- Local save errors are surfaced and do not crash

## Testing Requirements

- flutter test when available
- flutter analyze when available
- Manual/static lifecycle walkthrough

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
