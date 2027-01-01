# Daily Execution Sheet — Dhiren

**Thursday, 31 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-07` — QA report, repair, preview and local-workspace lifecycle  
**Priority / effort / status:** P0 / 6h / COMPLETED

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
| Status | COMPLETED |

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

**Local results for 2027-01-01**

- **DHI-07 passed the local checks.** The client verifies that the status, critical count and findings agree. A stored repair must have different HTML revision metadata and a fresh ID. The result card shows the ID beside its own report.
- **QA and publishing passed with mock HTTP.** The walkthrough followed `_audit()` through insertion of a new revision, reload, preview and `_publish()`. Only the passing revision reached the mock publisher. A partial repair with critical findings stayed blocked. Missing or reused repair IDs, inconsistent QA responses and a fresh publish rejection never enabled publishing.
- **Local storage passed on Windows.** The isolated file test verified queued writes, replacement, reload, malformed JSON, a blocked temporary file and recovery on the next save. Widget tests retained readable history, handled short IDs, surfaced save errors and disabled publishing for a corrupt report.
- **Preview checks passed.** JavaScript stays disabled. The navigation test permits the local blank page, its section links and HTTPS links with a host and no user information. Unsupported clients show a localized message. A native Android WebView run remains unverified.
- **Changed files.** Under `voicefront/lib`, the work covers `screens/chat_screen.dart`, `screens/webview_screen.dart`, `services/account_manager.dart`, `services/voicefront_backend_service.dart`, `services/copy.dart`, `widgets/storefront_result_card.dart` and `widgets/settings_drawer.dart`. Tests are in `voicefront/test/widget_test.dart`. Status is in this sheet and the two tracking logs. The previous local step is `71f2370`.
- **Evidence.** From `voicefront`, `flutter test --no-pub --reporter expanded` passed 33 tests. From the root, `python scripts/verify_step.py F1` ran `flutter analyze --no-pub --fatal-infos voicefront` with no issues. Both exited 0, as did `git diff --check`.
- **Failures resolved.** A rejected publish could leave the cached pass usable. A short version ID could break the drawer. The initial F1 run flagged braces and constructor initialization. Those checks now pass.
- **Handoff.** DHI-08 can use the typed QA and publish failures for safe messages. No cloud upload or native device run was attempted. Device testing carries forward to the DHI-10 platform check when tooling is available.
