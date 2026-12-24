# Daily Execution Sheet — Dhiren

**Friday, 25 December 2026**  
**Phase:** Phase 1 - Contracts and Core Stabilization  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-02` — Flutter text flow and rendering contract verification  
**Priority / effort / status:** P0 / 6h / NOT STARTED

> Daily note: First full implementation day.

## Daily Objective

Verify chat -> NLP -> draft edit -> layout -> QA -> preview behavior matches the service contracts.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 25 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `DHI-02` |
| Task title | Flutter text flow and rendering contract verification |
| Module | M07 Flutter |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Trace the client call chain, inspect request/response decoding and fix clear contract or error-handling defects without changing service-owned files.

1. Verify JSON payloads and response fields against API_CONTRACTS.md.
2. Inspect version header handling and QA repaired revision handling.
3. Run Flutter tests/analyze if available.
4. Fix client defects and log blockers.

## Exact Relevant File Paths

- `voicefront/lib/services/voicefront_backend_service.dart`
- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/lib/screens/draft_screen.dart`
- `voicefront/lib/screens/webview_screen.dart`
- `voicefront/test/widget_test.dart`

## Functions and Modules Involved

- `extractStorefront()`
- `generateLayout()`
- `runQa()`
- `_send()`
- `_render()`
- `_audit()`

## Dependencies

- SID-02
- DHI-01

## Potential Failures to Check Before Starting

- Flutter tooling unavailable
- Header name case mismatch
- Client sends invalid locale
- QA report shape changes

## Integration Requirements

Uses integration contracts and feeds APP integration checks.

DHI-03 starts localized layout work.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-02` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07 Flutter. Title: Flutter text flow and rendering contract verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/lib/services/voicefront_backend_service.dart, voicefront/lib/screens/chat_screen.dart, voicefront/lib/screens/draft_screen.dart, voicefront/lib/screens/webview_screen.dart, voicefront/test/widget_test.dart.
Relevant functions/modules: extractStorefront(), generateLayout(), runQa(), _send(), _render(), _audit().

Implement the following:
1. Verify JSON payloads and response fields against API_CONTRACTS.md.
2. Inspect version header handling and QA repaired revision handling.
3. Run Flutter tests/analyze if available.
4. Fix client defects and log blockers.

Expected behavior: Verify chat -> NLP -> draft edit -> layout -> QA -> preview behavior matches the service contracts. Trace the client call chain, inspect request/response decoding and fix clear contract or error-handling defects without changing service-owned files.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Flutter tooling unavailable
- Header name case mismatch
- Client sends invalid locale
- QA report shape changes

Testing requirements:
- flutter analyze
- flutter test
- Focused Dart static inspection

Acceptance criteria:
- Client requests match service contracts
- Version headers are handled correctly
- Non-200 responses are surfaced honestly

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-02` owned by Dhiren.
Title: Flutter text flow and rendering contract verification (module M07 Flutter).

Inspect the implementation in these files:
- voicefront/lib/services/voicefront_backend_service.dart
- voicefront/lib/screens/chat_screen.dart
- voicefront/lib/screens/draft_screen.dart
- voicefront/lib/screens/webview_screen.dart
- voicefront/test/widget_test.dart

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Trace the client call chain, inspect request/response decoding and fix clear contract or error-handling defects without changing service-owned files.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter analyze
- flutter test
- Focused Dart static inspection

Acceptance criteria to verify:
- Client requests match service contracts
- Version headers are handled correctly
- Non-200 responses are surfaced honestly

Failure modes to probe:
- Flutter tooling unavailable
- Header name case mismatch
- Client sends invalid locale
- QA report shape changes

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Verified client contract flow
- Flutter fixes or blocker list
- Updated tests

## Acceptance Criteria

- Client requests match service contracts
- Version headers are handled correctly
- Non-200 responses are surfaced honestly

## Testing Requirements

- flutter analyze
- flutter test
- Focused Dart static inspection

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
