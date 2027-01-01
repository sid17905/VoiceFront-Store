# Daily Execution Sheet — Dhiren

**Wednesday, 30 December 2026**  
**Phase:** Phase 2 - Feature Completion and Integration Increment 1  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-06` — Draft editing, localization and invalid-field UX  
**Priority / effort / status:** P1 / 6h / COMPLETED

> Daily note: Continue multilingual, persistence-decision and client work.

## Daily Objective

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
| Status | COMPLETED |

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

**Local results for 2027-01-01**

- **DHI-06 passed the local checks.** The editor checks the shop name, category and every item name before generating. Save retains unfinished rows and review prompts. The buttons stay visible while scrolling.
- **Editing and language checks passed.** Tests edited the shop name, category, description, products, hours, location and contact details without altering the original version. The English, Hindi and Marathi cases matched the selected page language to the layout `Accept-Language` header and continued to QA with mock responses.
- **Data retention passed.** The 60-item test scrolled past a blank shop name, blocked generation and saved all 60 rows, including an unnamed item priced at 45.
- **Files.** The changes cover `voicefront/lib/screens/draft_screen.dart`, `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/services/copy.dart`, `voicefront/test/widget_test.dart`, this status sheet and the tracking logs. The local merge base for this work is `f0efa0e`.
- **Evidence.** From the root, `python scripts/verify_step.py G2` was green before edits. `python scripts/verify_step.py F1` ran `flutter analyze --no-pub --fatal-infos voicefront` and returned green with no issues. From `voicefront`, `flutter test --no-pub --reporter expanded` passed 22 tests, up from 17 before the change. `git diff --check` exited 0.
- **Failures resolved.** The previous editor validated mounted fields only and filtered unnamed rows on save. The first test run also exposed mock header casing and F1 flagged a Dart null-aware element. Correcting the test helper resolved both without changing the assertions.
- **Handoff.** DHI-07 can use the saved draft and version flow. AAY-03 and AAY-06 still own live extraction evidence. The client used the frozen contract. No DHI-06 work carries forward.
