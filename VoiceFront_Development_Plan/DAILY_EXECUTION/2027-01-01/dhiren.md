# Daily Execution Sheet — Dhiren

**Friday, 1 January 2027**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-08` — Client configuration, errors and maps-scope decision  
**Priority / effort / status:** P1 / 6h / NOT STARTED

> Daily note: Harden security, infrastructure and documentation before the calendar boundary.

## Daily Objective

Verify API host/scheme configuration and client error handling, and close the Google Maps scope decision.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 1 January 2027 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `DHI-08` |
| Task title | Client configuration, errors and maps-scope decision |
| Module | M07/M04 |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect API_HOST/API_SCHEME defaults, Android cleartext settings, timeouts, BackendException handling and operator key flow; record whether text-only location is the accepted release behavior.

1. Verify emulator and desktop/localhost API host behavior.
2. Map status codes to actionable client messages.
3. Check operator-key guard.
4. Record maps decision and renderer implication.

## Exact Relevant File Paths

- `voicefront/lib/services/voicefront_backend_service.dart`
- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/android/app/src/main/AndroidManifest.xml`
- `services/layout-service/core/renderer.py`
- `services/layout-service/templates`

## Functions and Modules Involved

- `VoiceFrontBackendService._uri()`
- `_decode()`
- `_post()`
- `BackendException`
- `_renderLocation()`

## Dependencies

- SID-08
- SID-05
- DHI-02

## Potential Failures to Check Before Starting

- Android device cannot reach localhost host
- Cleartext blocked by OS
- Remote HTTP refuses API key
- Timeouts shorter than server work

## Integration Requirements

Aligns client config with deployment constraints.

SID-09 and SAR-11 use configuration guidance.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-08` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07/M04. Title: Client configuration, errors and maps-scope decision.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/lib/services/voicefront_backend_service.dart, voicefront/lib/screens/chat_screen.dart, voicefront/android/app/src/main/AndroidManifest.xml, services/layout-service/core/renderer.py, services/layout-service/templates.
Relevant functions/modules: VoiceFrontBackendService._uri(), _decode(), _post(), BackendException, _renderLocation().

Implement the following:
1. Verify emulator and desktop/localhost API host behavior.
2. Map status codes to actionable client messages.
3. Check operator-key guard.
4. Record maps decision and renderer implication.

Expected behavior: Verify API host/scheme configuration and client error handling, and close the Google Maps scope decision. Inspect API_HOST/API_SCHEME defaults, Android cleartext settings, timeouts, BackendException handling and operator key flow; record whether text-only location is the accepted release behavior.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Android device cannot reach localhost host
- Cleartext blocked by OS
- Remote HTTP refuses API key
- Timeouts shorter than server work

Testing requirements:
- flutter analyze when available
- Static configuration inspection

Acceptance criteria:
- API scheme/host behavior is documented
- Errors do not expose server internals
- Maps is either explicitly deferred or scheduled as new work

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-08` owned by Dhiren.
Title: Client configuration, errors and maps-scope decision (module M07/M04).

Inspect the implementation in these files:
- voicefront/lib/services/voicefront_backend_service.dart
- voicefront/lib/screens/chat_screen.dart
- voicefront/android/app/src/main/AndroidManifest.xml
- services/layout-service/core/renderer.py
- services/layout-service/templates

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect API_HOST/API_SCHEME defaults, Android cleartext settings, timeouts, BackendException handling and operator key flow; record whether text-only location is the accepted release behavior.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter analyze when available
- Static configuration inspection

Acceptance criteria to verify:
- API scheme/host behavior is documented
- Errors do not expose server internals
- Maps is either explicitly deferred or scheduled as new work

Failure modes to probe:
- Android device cannot reach localhost host
- Cleartext blocked by OS
- Remote HTTP refuses API key
- Timeouts shorter than server work

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Client configuration note
- Error-handling improvements
- Maps decision record

## Acceptance Criteria

- API scheme/host behavior is documented
- Errors do not expose server internals
- Maps is either explicitly deferred or scheduled as new work

## Testing Requirements

- flutter analyze when available
- Static configuration inspection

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
