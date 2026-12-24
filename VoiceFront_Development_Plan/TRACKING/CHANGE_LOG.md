# Change Log

This log records plan, scope, ownership, date, status and evidence changes. Do not silently edit a task away.

## Initial Plan Record — 2026-12-23

- Created the calendar plan on Wednesday, 23 December 2026; the team later shifted execution to Thursday, 24 December 2026 through Wednesday, 6 January 2027.
- The user approved plan generation and delegated closely related role assignment.
- The user explicitly assigned **Siddhesh as Integration Lead**.
- Assigned closely related ownership tracks:
  - Siddhesh: Architecture, contracts, security, integration and release.
  - Aayush: ASR, NLP and multilingual extraction.
  - Dhiren: Layout rendering and Flutter client.
  - Sarvesh: QA/repair, publish and infrastructure.
- Recorded current investigation baseline from the working tree:
  - Root tests: 120 passed, 3 skipped.
  - ASR: 11 passed.
  - NLP: 7 passed.
  - Layout: 2 passed.
  - QA: 23 passed.
  - Publish: 16 passed.
  - Standard total: 179 passed, 3 skipped.
  - Schema-drift check: passed.
  - Gated Chrome-channel localized matrix: passed.
  - Gated versioned publish/repair test: failed because the bad fixture's external image timed out offline; QA returned 500 and publish returned 502.
  - Flutter static analysis/test: not verified in this environment.
- Added mandatory daily failures/findings reporting, blocker tracking and carry-forward rules.

## Schedule Update — 2026-12-23

- At the team's request, execution start moved from Wednesday, 23 December 2026 to Thursday, 24 December 2026.
- All 12 planned working dates shifted forward by one working date; the plan now ends Wednesday, 6 January 2027.
- Task IDs, ownership, effort estimates, dependencies and acceptance criteria are unchanged.
- Daily execution directories and all master, individual, integration and tracking date references were updated.

## DHI-01 Baseline Update — 2026-12-24

- Scope: Dhiren's `DHI-01` only; no product source behavior was changed.
- Direct layout baseline: all five categories selected their expected template and palette and returned 4/4 assembled component sections with `has_components=True`.
- Renderer import failed because Jinja2 is absent; full layout pytest is blocked because project dependencies are not installed and PyPI access is blocked (B-009).
- Flutter, Dart, ADB and the Android emulator are unavailable (B-002); an Android project and widget test file are present, but `flutter analyze`, `flutter test` and build evidence cannot be produced here.
- Client inspection confirmed the text chain: NLP `8002` -> layout `8003` -> QA `8004` -> preview/publish `8005`; no service call exists for ASR `8001`.
- Preview/publish derives `version_id` from the shop name, while layout returns only `template_id` and `html`; `voicefront/lib/screens/draft_screen.dart` is absent (B-010).
- Marked `DHI-01` as `BLOCKED` in `PROGRESS_TRACKER.md`; no task is marked complete.

## Change Entry Template

| Date | Changed by | Type | Task/date/owner affected | Previous value | New value | Reason/evidence |
|---|---|---|---|---|---|---|
| YYYY-MM-DD | Name | Scope / Schedule / Ownership / Status / Evidence / Blocker | IDs | Previous | New | Reason |

## Required Change Rules

- Preserve original task IDs.
- Do not delete unfinished tasks; carry them forward with a revised target date.
- Recalculate dependencies after any schedule or scope change.
- Update the master plan, the individual plan and affected daily sheets together.
- Record who approved scope or ownership changes.
