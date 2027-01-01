# Daily Execution Sheet — Dhiren

**Wednesday, 6 January 2027**  
**Phase:** Phase 5 - Final Verification and Handover  
**Track:** Layout Rendering and Flutter Client Engineer  
**Task:** `DHI-12` — Final layout/Flutter regression and rehearsal support  
**Priority / effort / status:** P0 / 6h / COMPLETED

> Daily note: Final regression, rehearsal, documentation and sign-off.

## Daily Objective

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
| Status | COMPLETED |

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

**DHI-12 completed locally on 2027-01-01 IST for the January 6 plan.** DHI-11, SID-11, AAY-11 and SAR-11 were marked complete. The starting candidate was `2e5bc40`. The final client includes the result-card change in this same DHI-12 commit. The backend is unchanged from that candidate.

### Handoff to Siddhesh

**PASS for the local text rehearsal after merchant correction.** Keep the release decision with Siddhesh. The test used real loopback HTTP routes, fallback extraction, browser QA and a local publisher with stub AWS clients. The returned example.test URL identifies the simulated result only.

1. Serve `voicefront/build/web` on loopback and allow that origin for the five local services on ports 8001–8005. Use temporary generated and repaired bundle directories, QA history and the `PUBLISH_WITH_STUB_AWS` launcher from `tests/e2e/test_versioned_publish.py`. All five health checks returned 200. No live provider key or AWS credentials were used.
2. In Chrome at 900 × 1400, create an English draft with “Rahul Electronics in Pune sells Headphones Rs 3,499 and Laptop Rs 54,990.” Extraction returned HTTP 200, marked it valid and gave no warnings, but returned 3 and 54. **Do not rely on the extracted prices.** Correct both price fields to 3,499 and 54,990, save, reopen the in-memory draft and generate the preview.
3. The layout request carried Headphones 3499 and Laptop 54990. The generated version was `73b50c5c-4290-4026-87ab-33d8912500e3`. QA returned PASSED for this ID, with 0 findings, 0 critical and 0 repairs. Chrome exposed the same ID and QA result. WebView was unavailable as reported in the client. A separate Chrome tab with the exact generated HTML showed ₹3,499 and ₹54,990 and matching named JSON-LD offers.
4. Publish returned 401 without an operator key and wrote no upload. Entering the temporary local test key retried the same version. The service returned 200. All 6,516 captured bytes matched the audited HTML. The result card exposed the matching version URL before focus. The POST status sequence was 200, 200, 200, 401, 200. No ASR request or uncaught page error occurred.

**Rehearsal fix.** The first browser inspection filtered out grouped QA text. The full accessibility tree confirmed the ID. A second check showed that the visible URL was hidden from that tree until the result card received focus. Using a selection area alone merged its label with QA. A separate semantics container now exposes the URL independently. The original repair and reload test now checks that label and the final browser run verified it before focus.

### Regression evidence

| Check | Measured result |
|---|---|
| `python scripts/verify_step.py G2` and `python scripts/verify_step.py F1` at the root | G2 green on `2e5bc40`. F1 GREEN on the final client via the temporary Windows launcher. `flutter analyze --no-pub --fatal-infos voicefront` found no issues in 12.0 s. |
| `flutter test --no-pub --reporter expanded --concurrency=1` in `voicefront` | 73 passed in the final run. Flutter 3.47.2 and Dart 3.13.2. The focused “audit and repair keep separate reports” case passed separately with the new URL assertion. |
| Same Flutter command with `--plain-name "API configuration" --dart-define=API_HOST=<host> --dart-define=API_SCHEME=<scheme> test/widget_test.dart` | Six overrides passed on the original candidate. Tested localhost and 127.0.0.1 over HTTP, api.example.org over HTTP and HTTPS, a full URL as host, and ftp. The subsequent result-card fix did not change configuration. |
| `flutter build web --no-pub --no-web-resources-cdn --no-wasm-dry-run --dart-define=API_HOST=127.0.0.1` | Exit 0, built `build/web`. |
| `python -m pytest tests/layout -q -ra --basetemp <temp>` from root | 49 passed in 0.91 s. |
| `python -m pytest tests -q -ra --basetemp <temp>` in `services/layout-service` | 11 passed in 5.57 s. Used separate Python 3.12.16 processes and fresh working directories for pytest output. |
| `python -m pytest tests/test_layout_matrix.py -v -ra --basetemp <temp>` in that service | 4 passed in 2.74 s, also counted in the 11 above. Food, apparel, electronics, pharmacy and services × en, hi and mr × templates and components produced 30 base pages. The matrix checked locale, metadata, fragment targets, pricing and JSON-LD. |
| `python scripts/verify_step.py L6` | GREEN. 1 passed in 54.44 s on the default renderer. Chrome checked 15 pages at widths 320, 375, 768, 1024 and 1440. No critical findings across these 75 combinations under D-19. |
| `python -m pytest tests/e2e/test_versioned_publish.py::test_versioned_storefront_publish_and_repair -q -ra --basetemp <temp>` | 1 passed in 46.29 s. This separate local HTTP test exercised rejection, immutable repair revisions, reuse, exact HTML publication to a stub and refusal when QA was unavailable. |

The two browser tests ran with `RUN_BROWSER_PIPELINE=1`, `QA_CHROMIUM_CHANNEL=chrome`, `LAYOUT_APPROVED_COMPONENTS=0`, Playwright 1.47.0 and Chrome 159.0.8154.113. The default axe-core path was missing. `QA_AXE_CORE_PATH` pointed to a temporary installation of the CI version 4.14.0. The pytest-asyncio warning concerned the unset fixture loop scope. All checks above exited 0 and none skipped.

### Remaining limits and ownership

- **BLOCKED under B-018.** An Android build, actual microphone, permission dialogs, native WebView and TalkBack still require an Android host and device. The web trial cannot establish persistent draft storage or native preview. It reported both as unavailable. External font requests were blocked during rehearsal, so offline font coverage is unverified.
- **Open extraction defects.** Aayush owns BUG-001 and BUG-002. Check amounts and duplicate items manually until fixed, then repeat the electronics and café prompts against the generated pages. BUG-003 is still open in the defect register. An accessibility pass cannot establish factual accuracy.
- **Out of the rehearsal scope.** B-005 and B-017 cover live speech evidence. B-006 covers live S3 and CloudFront. No deployment or external publication occurred. Keep component mode opt-in. No release approval is implied.

**Changed files.** `voicefront/lib/widgets/storefront_result_card.dart`, `voicefront/test/widget_test.dart`, this daily sheet and the progress and change logs. The test services were stopped after the rehearsal.
