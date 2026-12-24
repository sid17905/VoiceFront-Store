# Dhiren — Individual Development Plan

## Role

**Technical track:** Layout Rendering and Flutter Client Engineer  
**Primary modules:** M04, M07

## Ownership Rules

- The task IDs below are the only scheduled tasks for this person and match `MASTER_DAY_BY_DAY_PLAN.md`.
- Do not modify another owner's files without an explicit integration handoff from Siddhesh.
- Preserve task IDs during carry-forward and report all failures and findings daily.
- No task is complete without command/test evidence or an explicit manual-verification note.

## Schedule Overview

| Date | Task ID | Task | Priority | Effort | Status |
|---|---|---|---|---|---|
| Thursday, 24 December 2026 | `DHI-01` | Layout and Flutter baseline verification | P0 | 2h | NOT STARTED |
| Friday, 25 December 2026 | `DHI-02` | Flutter text flow and rendering contract verification | P0 | 6h | NOT STARTED |
| Saturday, 26 December 2026 | `DHI-03` | Complete localized approved-component rendering | P0 | 7h | NOT STARTED |
| Monday, 28 December 2026 | `DHI-04` | Component-mode decision and full layout matrix | P0 | 6h | NOT STARTED |
| Tuesday, 29 December 2026 | `DHI-05` | Android voice flow and unsupported-platform behavior | P0 | 7h | NOT STARTED |
| Wednesday, 30 December 2026 | `DHI-06` | Draft editing, localization and invalid-field UX | P1 | 6h | NOT STARTED |
| Thursday, 31 December 2026 | `DHI-07` | QA report, repair, preview and local-workspace lifecycle | P0 | 6h | NOT STARTED |
| Friday, 1 January 2027 | `DHI-08` | Client configuration, errors and maps-scope decision | P1 | 6h | NOT STARTED |
| Saturday, 2 January 2027 | `DHI-09` | Client accessibility and usability check | P1 | 6h | NOT STARTED |
| Monday, 4 January 2027 | `DHI-10` | Final platform-scope decision and Flutter regression | P0 | 7h | NOT STARTED |
| Tuesday, 5 January 2027 | `DHI-11` | Resolve carried layout/client defects for release candidate | P0 | 7h | NOT STARTED |
| Wednesday, 6 January 2027 | `DHI-12` | Final layout/Flutter regression and rehearsal support | P0 | 6h | NOT STARTED |

## Operating Instructions

1. Before development, review this day's sheet, dependencies and previous-day report.
2. Use the DeepSeek prompt to implement only the day's assigned task.
3. Use the Astra prompt to inspect, test and challenge the implementation.
4. Record actual failures, findings, test output and handoff notes before closing the day.
5. Carry unfinished work forward under the same task ID; never silently remove or downgrade it.

---

## Thursday, 24 December 2026 — `DHI-01`

### Daily Objective

Confirm the current rendering and client baseline and identify environment limitations.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 24 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 0 - Mobilization and Baseline |
| Task ID | `DHI-01` |
| Task title | Layout and Flutter baseline verification |
| Module | M04/M07 Baseline |
| Priority | P0 |
| Estimated effort | 2h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run layout tests; inspect Flutter service calls and screen flow; check whether Flutter tooling is available; render a sample spec if possible and record results without changing feature behavior.

1. Run layout service tests.
2. Inspect Flutter entry and backend calls.
3. Check Flutter analyze/test availability.
4. Record baseline and blockers.

## Exact Relevant File Paths

- `services/layout-service/tests`
- `voicefront/lib/services/voicefront_backend_service.dart`
- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/lib/screens/draft_screen.dart`
- `voicefront/test/widget_test.dart`

## Functions and Modules Involved

- `render()`
- `generate_layout()`
- `VoiceFrontBackendService`

## Dependencies

- SID-01

## Potential Failures to Check Before Starting

- Flutter not installed or cannot start
- Layout browser scrape dependency unavailable
- Android emulator unreachable

## Integration Requirements

Provides client/rendering baseline to integration track.

DHI-02 verifies the text flow against the API contract.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-01` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M04/M07 Baseline. Title: Layout and Flutter baseline verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service/tests, voicefront/lib/services/voicefront_backend_service.dart, voicefront/lib/screens/chat_screen.dart, voicefront/lib/screens/draft_screen.dart, voicefront/test/widget_test.dart.
Relevant functions/modules: render(), generate_layout(), VoiceFrontBackendService.

Implement the following:
1. Run layout service tests.
2. Inspect Flutter entry and backend calls.
3. Check Flutter analyze/test availability.
4. Record baseline and blockers.

Expected behavior: Confirm the current rendering and client baseline and identify environment limitations. Run layout tests; inspect Flutter service calls and screen flow; check whether Flutter tooling is available; render a sample spec if possible and record results without changing feature behavior.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Flutter not installed or cannot start
- Layout browser scrape dependency unavailable
- Android emulator unreachable

Testing requirements:
- python -m pytest tests -q from services/layout-service
- flutter test when available
- flutter analyze when available

Acceptance criteria:
- Baseline is measured
- Toolchain limitations are explicit
- No source behavior is changed on day one

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-01` owned by Dhiren.
Title: Layout and Flutter baseline verification (module M04/M07 Baseline).

Inspect the implementation in these files:
- services/layout-service/tests
- voicefront/lib/services/voicefront_backend_service.dart
- voicefront/lib/screens/chat_screen.dart
- voicefront/lib/screens/draft_screen.dart
- voicefront/test/widget_test.dart

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run layout tests; inspect Flutter service calls and screen flow; check whether Flutter tooling is available; render a sample spec if possible and record results without changing feature behavior.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/layout-service
- flutter test when available
- flutter analyze when available

Acceptance criteria to verify:
- Baseline is measured
- Toolchain limitations are explicit
- No source behavior is changed on day one

Failure modes to probe:
- Flutter not installed or cannot start
- Layout browser scrape dependency unavailable
- Android emulator unreachable

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Layout/Flutter baseline note
- Blockers for missing tooling or browser

## Acceptance Criteria

- Baseline is measured
- Toolchain limitations are explicit
- No source behavior is changed on day one

## Testing Requirements

- python -m pytest tests -q from services/layout-service
- flutter test when available
- flutter analyze when available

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

---

## Friday, 25 December 2026 — `DHI-02`

### Daily Objective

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

---

## Saturday, 26 December 2026 — `DHI-03`

### Daily Objective

Ensure component-library rendering respects the requested locale instead of hardcoding English.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 26 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `DHI-03` |
| Task title | Complete localized approved-component rendering |
| Module | M04 Layout |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Extend render_components() to receive/build the correct locale context, pass locale from the router where appropriate, add regression tests for localized component output and fallback safety.

1. Confirm current hardcoded lang behavior.
2. Add locale support without changing safe escaping or component choice.
3. Add tests for en/hi/mr component pages.
4. Run layout tests and saferender checks.

## Exact Relevant File Paths

- `services/layout-service/core/renderer.py`
- `services/layout-service/routers/generate.py`
- `services/layout-service/tests/test_components.py`
- `services/layout-service/tests/test_render.py`

## Functions and Modules Involved

- `render_components()`
- `_build_context()`
- `generate_layout()`
- `pick_components()`

## Dependencies

- DHI-01

## Potential Failures to Check Before Starting

- Component HTML assumes English labels
- Locale ignored for fallback template
- Sandboxed rendering breaks template syntax
- Existing component snapshots change unexpectedly

## Integration Requirements

Needed by Dhiren's matrix and Sarvesh's QA checks.

DHI-04 decides whether component mode is enabled and runs the matrix.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-03` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M04 Layout. Title: Complete localized approved-component rendering.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service/core/renderer.py, services/layout-service/routers/generate.py, services/layout-service/tests/test_components.py, services/layout-service/tests/test_render.py.
Relevant functions/modules: render_components(), _build_context(), generate_layout(), pick_components().

Implement the following:
1. Confirm current hardcoded lang behavior.
2. Add locale support without changing safe escaping or component choice.
3. Add tests for en/hi/mr component pages.
4. Run layout tests and saferender checks.

Expected behavior: Ensure component-library rendering respects the requested locale instead of hardcoding English. Extend render_components() to receive/build the correct locale context, pass locale from the router where appropriate, add regression tests for localized component output and fallback safety.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Component HTML assumes English labels
- Locale ignored for fallback template
- Sandboxed rendering breaks template syntax
- Existing component snapshots change unexpectedly

Testing requirements:
- python -m pytest tests -q from services/layout-service
- python -m pytest tests/layout -q from repository root

Acceptance criteria:
- Component output declares the requested supported locale
- Escaping remains safe
- Missing component variants still fall back
- Existing tests remain intact

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-03` owned by Dhiren.
Title: Complete localized approved-component rendering (module M04 Layout).

Inspect the implementation in these files:
- services/layout-service/core/renderer.py
- services/layout-service/routers/generate.py
- services/layout-service/tests/test_components.py
- services/layout-service/tests/test_render.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Extend render_components() to receive/build the correct locale context, pass locale from the router where appropriate, add regression tests for localized component output and fallback safety.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/layout-service
- python -m pytest tests/layout -q from repository root

Acceptance criteria to verify:
- Component output declares the requested supported locale
- Escaping remains safe
- Missing component variants still fall back
- Existing tests remain intact

Failure modes to probe:
- Component HTML assumes English labels
- Locale ignored for fallback template
- Sandboxed rendering breaks template syntax
- Existing component snapshots change unexpectedly

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Localized component renderer
- Component locale tests
- No regression in monolithic templates

## Acceptance Criteria

- Component output declares the requested supported locale
- Escaping remains safe
- Missing component variants still fall back
- Existing tests remain intact

## Testing Requirements

- python -m pytest tests -q from services/layout-service
- python -m pytest tests/layout -q from repository root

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

---

## Monday, 28 December 2026 — `DHI-04`

### Daily Objective

Validate all categories and locales in both supported rendering paths and record the deployment-mode decision.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 28 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `DHI-04` |
| Task title | Component-mode decision and full layout matrix |
| Module | M04 Layout |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.

1. Run category x locale rendering matrix.
2. Validate required links and JSON-LD.
3. Count and group approved variants by section/category.
4. Record whether LAYOUT_APPROVED_COMPONENTS should remain 0 or become 1.

## Exact Relevant File Paths

- `services/layout-service/core/component_picker.py`
- `services/layout-service/core/renderer.py`
- `services/layout-service/templates`
- `data/component-library`
- `infra/docker/docker-compose.dev.yml`

## Functions and Modules Involved

- `pick_components()`
- `has_components()`
- `render()`
- `render_components()`

## Dependencies

- DHI-03

## Potential Failures to Check Before Starting

- Component-mode output differs from monolith unexpectedly
- Some tile labels remain English
- JSON-LD duplicates or escapes incorrectly

## Integration Requirements

M1 checkpoint; informs Compose default and Sarvesh QA.

SAR-03 and SAR-07 use both rendering modes in QA.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-04` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M04 Layout. Title: Component-mode decision and full layout matrix.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service/core/component_picker.py, services/layout-service/core/renderer.py, services/layout-service/templates, data/component-library, infra/docker/docker-compose.dev.yml.
Relevant functions/modules: pick_components(), has_components(), render(), render_components().

Implement the following:
1. Run category x locale rendering matrix.
2. Validate required links and JSON-LD.
3. Count and group approved variants by section/category.
4. Record whether LAYOUT_APPROVED_COMPONENTS should remain 0 or become 1.

Expected behavior: Validate all categories and locales in both supported rendering paths and record the deployment-mode decision. Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Component-mode output differs from monolith unexpectedly
- Some tile labels remain English
- JSON-LD duplicates or escapes incorrectly

Testing requirements:
- python -m pytest tests -q from services/layout-service
- Local render matrix script using public renderer functions

Acceptance criteria:
- All 15 category/locale combinations render
- Each category has approved variants for all four sections
- Decision is recorded in change/blocker log

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-04` owned by Dhiren.
Title: Component-mode decision and full layout matrix (module M04 Layout).

Inspect the implementation in these files:
- services/layout-service/core/component_picker.py
- services/layout-service/core/renderer.py
- services/layout-service/templates
- data/component-library
- infra/docker/docker-compose.dev.yml

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/layout-service
- Local render matrix script using public renderer functions

Acceptance criteria to verify:
- All 15 category/locale combinations render
- Each category has approved variants for all four sections
- Decision is recorded in change/blocker log

Failure modes to probe:
- Component-mode output differs from monolith unexpectedly
- Some tile labels remain English
- JSON-LD duplicates or escapes incorrectly

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Layout matrix result
- Component inventory
- Deployment-mode recommendation

## Acceptance Criteria

- All 15 category/locale combinations render
- Each category has approved variants for all four sections
- Decision is recorded in change/blocker log

## Testing Requirements

- python -m pytest tests -q from services/layout-service
- Local render matrix script using public renderer functions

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

---

## Tuesday, 29 December 2026 — `DHI-05`

### Daily Objective

Validate Android recording through ASR and ensure unsupported platforms fail clearly rather than silently.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 29 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `DHI-05` |
| Task title | Android voice flow and unsupported-platform behavior |
| Module | M07 Flutter |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect MethodChannel recorder and Android code; trace permission denial, recording limit, stop/empty recording and 503 behavior; add platform capability UX or clear error messages without pretending other platforms record.

1. Trace start/stop channel calls and WAV construction.
2. Verify permission and error paths.
3. Confirm unsupported platforms show an actionable notice.
4. Coordinate backend checks with Aayush.

## Exact Relevant File Paths

- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/android/app/src/main/kotlin/com/voicefront/voicefront/MainActivity.kt`
- `voicefront/android/app/src/main/AndroidManifest.xml`
- `voicefront/lib/services/voicefront_backend_service.dart`

## Functions and Modules Involved

- `_record()`
- `_finishRecording()`
- `VoiceFrontBackendService.transcribe()`
- `MainActivity.startRecording()`
- `MainActivity.stopRecording()`

## Dependencies

- AAY-02
- AAY-05
- DHI-02

## Potential Failures to Check Before Starting

- No emulator/device
- Permission request requires activity result handling
- UTF-8 file path issues
- ASR returns 503 and UI shows generic error

## Integration Requirements

Voice integration with Aayush and Siddhesh.

SID-09 records voice integration evidence.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-05` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07 Flutter. Title: Android voice flow and unsupported-platform behavior.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/lib/screens/chat_screen.dart, voicefront/android/app/src/main/kotlin/com/voicefront/voicefront/MainActivity.kt, voicefront/android/app/src/main/AndroidManifest.xml, voicefront/lib/services/voicefront_backend_service.dart.
Relevant functions/modules: _record(), _finishRecording(), VoiceFrontBackendService.transcribe(), MainActivity.startRecording(), MainActivity.stopRecording().

Implement the following:
1. Trace start/stop channel calls and WAV construction.
2. Verify permission and error paths.
3. Confirm unsupported platforms show an actionable notice.
4. Coordinate backend checks with Aayush.

Expected behavior: Validate Android recording through ASR and ensure unsupported platforms fail clearly rather than silently. Inspect MethodChannel recorder and Android code; trace permission denial, recording limit, stop/empty recording and 503 behavior; add platform capability UX or clear error messages without pretending other platforms record.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- No emulator/device
- Permission request requires activity result handling
- UTF-8 file path issues
- ASR returns 503 and UI shows generic error

Testing requirements:
- flutter analyze when available
- flutter test when available
- Android build or device manual test when available

Acceptance criteria:
- Android path produces a valid WAV request
- Permission denial is explained
- Unsupported recording platforms do not claim success

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-05` owned by Dhiren.
Title: Android voice flow and unsupported-platform behavior (module M07 Flutter).

Inspect the implementation in these files:
- voicefront/lib/screens/chat_screen.dart
- voicefront/android/app/src/main/kotlin/com/voicefront/voicefront/MainActivity.kt
- voicefront/android/app/src/main/AndroidManifest.xml
- voicefront/lib/services/voicefront_backend_service.dart

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect MethodChannel recorder and Android code; trace permission denial, recording limit, stop/empty recording and 503 behavior; add platform capability UX or clear error messages without pretending other platforms record.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter analyze when available
- flutter test when available
- Android build or device manual test when available

Acceptance criteria to verify:
- Android path produces a valid WAV request
- Permission denial is explained
- Unsupported recording platforms do not claim success

Failure modes to probe:
- No emulator/device
- Permission request requires activity result handling
- UTF-8 file path issues
- ASR returns 503 and UI shows generic error

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Voice-flow verification note
- Client error-handling fixes
- Documented platform limitation

## Acceptance Criteria

- Android path produces a valid WAV request
- Permission denial is explained
- Unsupported recording platforms do not claim success

## Testing Requirements

- flutter analyze when available
- flutter test when available
- Android build or device manual test when available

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

---

## Wednesday, 30 December 2026 — `DHI-06`

### Daily Objective

Ensure users can correct extraction errors and understand locale-sensitive generated pages.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 30 December 2026 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `DHI-06` |
| Task title | Draft editing, localization and invalid-field UX |
| Module | M07 Flutter |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect DraftScreen and copy/localization tables; verify required fields, blank shop-name handling, product editing, locale selection and validation messages for English/Hindi/Marathi.

1. Test editing of name, category, products, contact, hours and location.
2. Verify invalid_fields are mapped to user-facing issues.
3. Check all three locale strings and layout locale handoff.
4. Fix defects and add widget/unit tests if supported.

## Exact Relevant File Paths

- `voicefront/lib/screens/draft_screen.dart`
- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/lib/services/copy.dart`
- `voicefront/lib/services/account_manager.dart`

## Functions and Modules Involved

- `DraftScreen`
- `VoiceFrontCopy`
- `_edit()`
- `StorefrontVersion`

## Dependencies

- AAY-03
- AAY-06
- DHI-02

## Potential Failures to Check Before Starting

- Hindi/Marathi copy missing a key
- Editing nested product fields mutates saved versions
- Empty shop name still submits
- Large product list is unusable

## Integration Requirements

Uses NLP invalid_fields and feeds layout locale.

DHI-07 verifies QA and version lifecycle UX.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-06` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07 Flutter. Title: Draft editing, localization and invalid-field UX.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/lib/screens/draft_screen.dart, voicefront/lib/screens/chat_screen.dart, voicefront/lib/services/copy.dart, voicefront/lib/services/account_manager.dart.
Relevant functions/modules: DraftScreen, VoiceFrontCopy, _edit(), StorefrontVersion.

Implement the following:
1. Test editing of name, category, products, contact, hours and location.
2. Verify invalid_fields are mapped to user-facing issues.
3. Check all three locale strings and layout locale handoff.
4. Fix defects and add widget/unit tests if supported.

Expected behavior: Ensure users can correct extraction errors and understand locale-sensitive generated pages. Inspect DraftScreen and copy/localization tables; verify required fields, blank shop-name handling, product editing, locale selection and validation messages for English/Hindi/Marathi.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Hindi/Marathi copy missing a key
- Editing nested product fields mutates saved versions
- Empty shop name still submits
- Large product list is unusable

Testing requirements:
- flutter test when available
- flutter analyze when available

Acceptance criteria:
- Users can repair incomplete specs
- Locale labels and generated Accept-Language agree
- No user input is silently dropped

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-06` owned by Dhiren.
Title: Draft editing, localization and invalid-field UX (module M07 Flutter).

Inspect the implementation in these files:
- voicefront/lib/screens/draft_screen.dart
- voicefront/lib/screens/chat_screen.dart
- voicefront/lib/services/copy.dart
- voicefront/lib/services/account_manager.dart

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect DraftScreen and copy/localization tables; verify required fields, blank shop-name handling, product editing, locale selection and validation messages for English/Hindi/Marathi.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter test when available
- flutter analyze when available

Acceptance criteria to verify:
- Users can repair incomplete specs
- Locale labels and generated Accept-Language agree
- No user input is silently dropped

Failure modes to probe:
- Hindi/Marathi copy missing a key
- Editing nested product fields mutates saved versions
- Empty shop name still submits
- Large product list is unusable

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Draft/localization validation
- UX fixes
- Widget or unit tests

## Acceptance Criteria

- Users can repair incomplete specs
- Locale labels and generated Accept-Language agree
- No user input is silently dropped

## Testing Requirements

- flutter test when available
- flutter analyze when available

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

---

## Thursday, 31 December 2026 — `DHI-07`

### Daily Objective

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

---

## Friday, 1 January 2027 — `DHI-08`

### Daily Objective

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

---

## Saturday, 2 January 2027 — `DHI-09`

### Daily Objective

Check keyboard focus, labels, contrast, touch targets, localization and error messages in the Flutter client.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 2 January 2027 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `DHI-09` |
| Task title | Client accessibility and usability check |
| Module | M07 Flutter |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect widget semantics and source styles; run available Flutter accessibility checks; record concrete issues and fix high-impact items in client-owned files.

1. Inspect semantics, labels and focus order.
2. Check touch target sizes and text scaling.
3. Verify error/empty states in all locales.
4. Fix issues or log blockers.

## Exact Relevant File Paths

- `voicefront/lib/main.dart`
- `voicefront/lib/screens/chat_screen.dart`
- `voicefront/lib/screens/draft_screen.dart`
- `voicefront/lib/screens/webview_screen.dart`
- `voicefront/lib/theme/app_theme.dart`

## Functions and Modules Involved

- `MaterialApp`
- `ChatScreen`
- `DraftScreen`
- `StorefrontPreviewScreen`
- `ThemeData`

## Dependencies

- DHI-06
- DHI-07

## Potential Failures to Check Before Starting

- No accessibility tooling
- Custom widgets lack semantics
- Long translated strings overflow

## Integration Requirements

Supports release quality and user-facing acceptance.

DHI-11 includes defects in release-candidate fixes.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-09` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07 Flutter. Title: Client accessibility and usability check.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/lib/main.dart, voicefront/lib/screens/chat_screen.dart, voicefront/lib/screens/draft_screen.dart, voicefront/lib/screens/webview_screen.dart, voicefront/lib/theme/app_theme.dart.
Relevant functions/modules: MaterialApp, ChatScreen, DraftScreen, StorefrontPreviewScreen, ThemeData.

Implement the following:
1. Inspect semantics, labels and focus order.
2. Check touch target sizes and text scaling.
3. Verify error/empty states in all locales.
4. Fix issues or log blockers.

Expected behavior: Check keyboard focus, labels, contrast, touch targets, localization and error messages in the Flutter client. Inspect widget semantics and source styles; run available Flutter accessibility checks; record concrete issues and fix high-impact items in client-owned files.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- No accessibility tooling
- Custom widgets lack semantics
- Long translated strings overflow

Testing requirements:
- flutter test when available
- flutter analyze when available
- Manual device/browser review when available

Acceptance criteria:
- Primary controls have labels
- Errors are visible without relying on color
- Supported locales remain readable

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-09` owned by Dhiren.
Title: Client accessibility and usability check (module M07 Flutter).

Inspect the implementation in these files:
- voicefront/lib/main.dart
- voicefront/lib/screens/chat_screen.dart
- voicefront/lib/screens/draft_screen.dart
- voicefront/lib/screens/webview_screen.dart
- voicefront/lib/theme/app_theme.dart

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect widget semantics and source styles; run available Flutter accessibility checks; record concrete issues and fix high-impact items in client-owned files.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter test when available
- flutter analyze when available
- Manual device/browser review when available

Acceptance criteria to verify:
- Primary controls have labels
- Errors are visible without relying on color
- Supported locales remain readable

Failure modes to probe:
- No accessibility tooling
- Custom widgets lack semantics
- Long translated strings overflow

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Accessibility checklist
- Client fixes
- Residual limitations

## Acceptance Criteria

- Primary controls have labels
- Errors are visible without relying on color
- Supported locales remain readable

## Testing Requirements

- flutter test when available
- flutter analyze when available
- Manual device/browser review when available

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

---

## Monday, 4 January 2027 — `DHI-10`

### Daily Objective

Close the supported-platform scope and verify the client build/test state.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 4 January 2027 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `DHI-10` |
| Task title | Final platform-scope decision and Flutter regression |
| Module | M07 Release Hardening |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run available Flutter analyze/test/build checks; document Android as verified or blocked; do not claim iOS/Windows/Web recording; implement small regressions found in integration.

1. Run Flutter analyze and test if toolchain is available.
2. Check supported platform documentation against code.
3. Fix integration regressions.
4. Record blockers for unavailable build tools.

## Exact Relevant File Paths

- `voicefront/pubspec.yaml`
- `voicefront/test/widget_test.dart`
- `voicefront/lib`
- `voicefront/android`

## Functions and Modules Involved

- `Flutter test/analyze`
- `Android recording channel`
- `Chat/backend service`

## Dependencies

- DHI-05
- DHI-07
- SID-10

## Potential Failures to Check Before Starting

- Flutter toolchain absent
- Android build failure
- Widget test stale
- Platform permissions differ

## Integration Requirements

M3/M4 client hardening.

DHI-11 finishes carried defects.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-10` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M07 Release Hardening. Title: Final platform-scope decision and Flutter regression.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: voicefront/pubspec.yaml, voicefront/test/widget_test.dart, voicefront/lib, voicefront/android.
Relevant functions/modules: Flutter test/analyze, Android recording channel, Chat/backend service.

Implement the following:
1. Run Flutter analyze and test if toolchain is available.
2. Check supported platform documentation against code.
3. Fix integration regressions.
4. Record blockers for unavailable build tools.

Expected behavior: Close the supported-platform scope and verify the client build/test state. Run available Flutter analyze/test/build checks; document Android as verified or blocked; do not claim iOS/Windows/Web recording; implement small regressions found in integration.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Flutter toolchain absent
- Android build failure
- Widget test stale
- Platform permissions differ

Testing requirements:
- flutter analyze
- flutter test
- Android build or device run when available

Acceptance criteria:
- Supported platform claim matches code and evidence
- Any Flutter defects are fixed or carried
- No silent failure on unsupported platforms

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-10` owned by Dhiren.
Title: Final platform-scope decision and Flutter regression (module M07 Release Hardening).

Inspect the implementation in these files:
- voicefront/pubspec.yaml
- voicefront/test/widget_test.dart
- voicefront/lib
- voicefront/android

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run available Flutter analyze/test/build checks; document Android as verified or blocked; do not claim iOS/Windows/Web recording; implement small regressions found in integration.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- flutter analyze
- flutter test
- Android build or device run when available

Acceptance criteria to verify:
- Supported platform claim matches code and evidence
- Any Flutter defects are fixed or carried
- No silent failure on unsupported platforms

Failure modes to probe:
- Flutter toolchain absent
- Android build failure
- Widget test stale
- Platform permissions differ

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Platform support statement
- Flutter regression result
- Fixes or blocker log

## Acceptance Criteria

- Supported platform claim matches code and evidence
- Any Flutter defects are fixed or carried
- No silent failure on unsupported platforms

## Testing Requirements

- flutter analyze
- flutter test
- Android build or device run when available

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

---

## Tuesday, 5 January 2027 — `DHI-11`

### Daily Objective

Close prioritized carry-forward defects in layout and Flutter before final rehearsal.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 5 January 2027 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 4 - Release Candidate and Staging |
| Task ID | `DHI-11` |
| Task title | Resolve carried layout/client defects for release candidate |
| Module | M04/M07 Release Candidate |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Review blockers from DHI-05 through DHI-10; fix high-priority client or layout issues; rerun layout and Flutter checks; prepare accurate module notes.

1. Select carried defects by release impact.
2. Implement minimal fixes with tests.
3. Rerun layout tests and Flutter checks.
4. Report evidence and remaining blockers.

## Exact Relevant File Paths

- `services/layout-service`
- `voicefront/lib`
- `voicefront/test`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Layout render pipeline`
- `Flutter chat-to-publish flow`

## Dependencies

- DHI-08
- DHI-09
- DHI-10

## Potential Failures to Check Before Starting

- Late fixes regress template rendering
- Flutter environment still unavailable
- Cross-owner service change needed

## Integration Requirements

Release-candidate input for SID-11 and SAR-11.

DHI-12 performs final client/layout rehearsal.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-11` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M04/M07 Release Candidate. Title: Resolve carried layout/client defects for release candidate.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service, voicefront/lib, voicefront/test, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Layout render pipeline, Flutter chat-to-publish flow.

Implement the following:
1. Select carried defects by release impact.
2. Implement minimal fixes with tests.
3. Rerun layout tests and Flutter checks.
4. Report evidence and remaining blockers.

Expected behavior: Close prioritized carry-forward defects in layout and Flutter before final rehearsal. Review blockers from DHI-05 through DHI-10; fix high-priority client or layout issues; rerun layout and Flutter checks; prepare accurate module notes.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Late fixes regress template rendering
- Flutter environment still unavailable
- Cross-owner service change needed

Testing requirements:
- python -m pytest tests -q from services/layout-service
- flutter analyze/test when available

Acceptance criteria:
- No known P0 layout/client defect remains without a blocker
- Safe escaping and version behavior are preserved

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-11` owned by Dhiren.
Title: Resolve carried layout/client defects for release candidate (module M04/M07 Release Candidate).

Inspect the implementation in these files:
- services/layout-service
- voicefront/lib
- voicefront/test
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Review blockers from DHI-05 through DHI-10; fix high-priority client or layout issues; rerun layout and Flutter checks; prepare accurate module notes.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/layout-service
- flutter analyze/test when available

Acceptance criteria to verify:
- No known P0 layout/client defect remains without a blocker
- Safe escaping and version behavior are preserved

Failure modes to probe:
- Late fixes regress template rendering
- Flutter environment still unavailable
- Cross-owner service change needed

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Resolved layout/client defects
- Release-candidate evidence
- Module notes

## Acceptance Criteria

- No known P0 layout/client defect remains without a blocker
- Safe escaping and version behavior are preserved

## Testing Requirements

- python -m pytest tests -q from services/layout-service
- flutter analyze/test when available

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

---

## Wednesday, 6 January 2027 — `DHI-12`

### Daily Objective

Provide final client/layout evidence and run the demo client path during rehearsal.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 6 January 2027 |
| Team member | Dhiren |
| Technical track | Layout Rendering and Flutter Client Engineer |
| Project phase | Phase 5 - Final Verification and Handover |
| Task ID | `DHI-12` |
| Task title | Final layout/Flutter regression and rehearsal support |
| Module | M11 Release |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.

1. Run layout tests and render matrix.
2. Run Flutter analyze/test/build if available.
3. Perform rehearsal path with current backend.
4. Record outcomes and remaining blockers.

## Exact Relevant File Paths

- `services/layout-service/tests`
- `voicefront/lib`
- `voicefront/test`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Final layout regression`
- `Client rehearsal`

## Dependencies

- DHI-11
- SID-11
- AAY-11
- SAR-11

## Potential Failures to Check Before Starting

- Device/toolchain unavailable
- Backend not running
- Late UI regression

## Integration Requirements

M5 final release evidence.

Siddhesh records the final sign-off decision.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `DHI-12` in repository `F:\VoiceFront-Store`.
Owner: Dhiren. Module: M11 Release. Title: Final layout/Flutter regression and rehearsal support.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/layout-service/tests, voicefront/lib, voicefront/test, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Final layout regression, Client rehearsal.

Implement the following:
1. Run layout tests and render matrix.
2. Run Flutter analyze/test/build if available.
3. Perform rehearsal path with current backend.
4. Record outcomes and remaining blockers.

Expected behavior: Provide final client/layout evidence and run the demo client path during rehearsal. Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Device/toolchain unavailable
- Backend not running
- Late UI regression

Testing requirements:
- Layout service pytest
- Layout/root rendering tests
- Flutter checks when available

Acceptance criteria:
- Results are measured
- Unavailable checks are explicit
- Demo client path works or blocker is documented

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `DHI-12` owned by Dhiren.
Title: Final layout/Flutter regression and rehearsal support (module M11 Release).

Inspect the implementation in these files:
- services/layout-service/tests
- voicefront/lib
- voicefront/test
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- Layout service pytest
- Layout/root rendering tests
- Flutter checks when available

Acceptance criteria to verify:
- Results are measured
- Unavailable checks are explicit
- Demo client path works or blocker is documented

Failure modes to probe:
- Device/toolchain unavailable
- Backend not running
- Late UI regression

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final layout/client evidence
- Rehearsal notes

## Acceptance Criteria

- Results are measured
- Unavailable checks are explicit
- Demo client path works or blocker is documented

## Testing Requirements

- Layout service pytest
- Layout/root rendering tests
- Flutter checks when available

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
