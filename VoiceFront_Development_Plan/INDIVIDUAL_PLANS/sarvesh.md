# Sarvesh — Individual Development Plan

## Role

**Technical track:** QA, Repair, Publishing and Infrastructure Engineer  
**Primary modules:** M05, M06, M10

## Ownership Rules

- The task IDs below are the only scheduled tasks for this person and match `MASTER_DAY_BY_DAY_PLAN.md`.
- Do not modify another owner's files without an explicit integration handoff from Siddhesh.
- Preserve task IDs during carry-forward and report all failures and findings daily.
- No task is complete without command/test evidence or an explicit manual-verification note.

## Schedule Overview

| Date | Task ID | Task | Priority | Effort | Status |
|---|---|---|---|---|---|
| Thursday, 24 December 2026 | `SAR-01` | QA/publish baseline and browser dependency diagnosis | P0 | 2h | NOT STARTED |
| Friday, 25 December 2026 | `SAR-02` | Deterministic browser fixture handling and publish QA gate | P0 | 7h | NOT STARTED |
| Saturday, 26 December 2026 | `SAR-03` | QA rule coverage audit and decision on rule-count scope | P0 | 6h | NOT STARTED |
| Monday, 28 December 2026 | `SAR-04` | Repair confirmation and byte-identical publication verification | P0 | 6h | NOT STARTED |
| Tuesday, 29 December 2026 | `SAR-05` | SORT/LEARN SQLite verification and publish configuration validation | P1 | 6h | NOT STARTED |
| Wednesday, 30 December 2026 | `SAR-06` | Repair-learning scope decision and S3/CloudFront safety verification | P1 | 6h | NOT STARTED |
| Thursday, 31 December 2026 | `SAR-07` | Browser QA report and controlled publish smoke evidence | P0 | 7h | NOT STARTED |
| Friday, 1 January 2027 | `SAR-08` | Compose build/runtime and container hardening checks | P0 | 6h | NOT STARTED |
| Saturday, 2 January 2027 | `SAR-09` | Terraform plan and deployment configuration decision | P1 | 6h | NOT STARTED |
| Monday, 4 January 2027 | `SAR-10` | Integrated browser/failure-path verification and final QA report | P0 | 7h | NOT STARTED |
| Tuesday, 5 January 2027 | `SAR-11` | Deployment runbook, staging decision and carried QA/publish fixes | P0 | 7h | NOT STARTED |
| Wednesday, 6 January 2027 | `SAR-12` | Final QA/publish regression and release readiness confirmation | P0 | 6h | NOT STARTED |

## Operating Instructions

1. Before development, review this day's sheet, dependencies and previous-day report.
2. Use the DeepSeek prompt to implement only the day's assigned task.
3. Use the Astra prompt to inspect, test and challenge the implementation.
4. Record actual failures, findings, test output and handoff notes before closing the day.
5. Carry unfinished work forward under the same task ID; never silently remove or downgrade it.

---

## Thursday, 24 December 2026 — `SAR-01`

### Daily Objective

Record QA and publish baseline, including the exact browser/axe requirements.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Thursday, 24 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 0 - Mobilization and Baseline |
| Task ID | `SAR-01` |
| Task title | QA/publish baseline and browser dependency diagnosis |
| Module | M05/M06 Baseline |
| Priority | P0 |
| Estimated effort | 2h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.

1. Run QA and publish service tests.
2. Check axe-core and browser availability.
3. Record the documented QA_CHROMIUM_CHANNEL path.
4. Log baseline blockers.

## Exact Relevant File Paths

- `services/qa-service/tests`
- `services/publish-service/tests`
- `services/qa-service/core/detect_engine.py`
- `tests/e2e/test_versioned_publish.py`
- `data/seed/rendered_bundles`

## Functions and Modules Involved

- `detect_violations()`
- `publish()`
- `_server_side_qa_passed_check()`

## Dependencies

- SID-01

## Potential Failures to Check Before Starting

- Playwright managed browser missing
- Chrome channel unavailable
- Axe-core path missing
- External resources in fixture delay load

## Integration Requirements

Supplies QA/publish baseline to integration track.

SAR-02 fixes deterministic fixture execution and verifies publish gate.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-01` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06 Baseline. Title: QA/publish baseline and browser dependency diagnosis.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/tests, services/publish-service/tests, services/qa-service/core/detect_engine.py, tests/e2e/test_versioned_publish.py, data/seed/rendered_bundles.
Relevant functions/modules: detect_violations(), publish(), _server_side_qa_passed_check().

Implement the following:
1. Run QA and publish service tests.
2. Check axe-core and browser availability.
3. Record the documented QA_CHROMIUM_CHANNEL path.
4. Log baseline blockers.

Expected behavior: Record QA and publish baseline, including the exact browser/axe requirements. Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Playwright managed browser missing
- Chrome channel unavailable
- Axe-core path missing
- External resources in fixture delay load

Testing requirements:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria:
- Tests and environment prerequisites are separated
- No browser failure is hidden
- No fixture or test assertion is weakened

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-01` owned by Sarvesh.
Title: QA/publish baseline and browser dependency diagnosis (module M05/M06 Baseline).

Inspect the implementation in these files:
- services/qa-service/tests
- services/publish-service/tests
- services/qa-service/core/detect_engine.py
- tests/e2e/test_versioned_publish.py
- data/seed/rendered_bundles

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria to verify:
- Tests and environment prerequisites are separated
- No browser failure is hidden
- No fixture or test assertion is weakened

Failure modes to probe:
- Playwright managed browser missing
- Chrome channel unavailable
- Axe-core path missing
- External resources in fixture delay load

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- QA/publish baseline note
- Browser dependency blocker list

## Acceptance Criteria

- Tests and environment prerequisites are separated
- No browser failure is hidden
- No fixture or test assertion is weakened

## Testing Requirements

- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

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

## Friday, 25 December 2026 — `SAR-02`

### Daily Objective

Prevent offline/external-resource hangs without weakening QA findings or publish fail-closed behavior.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 25 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SAR-02` |
| Task title | Deterministic browser fixture handling and publish QA gate |
| Module | M05/M06 QA/Publish |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.

1. Reproduce fixture timeout with no external network.
2. Add a bounded, explicit resource policy or timeout handling that still records a finding.
3. Add regression tests for external-resource failure.
4. Rerun QA, publish and browser E2E.

## Exact Relevant File Paths

- `services/qa-service/core/detect_engine.py`
- `services/qa-service/tests`
- `services/publish-service/routers/publish.py`
- `services/publish-service/tests`
- `tests/e2e/test_versioned_publish.py`

## Functions and Modules Involved

- `detect_violations()`
- `_run_axe()`
- `_run_custom_checks()`
- `_server_side_qa_passed_check()`
- `publish()`

## Dependencies

- SAR-01

## Potential Failures to Check Before Starting

- Blocking requests hides a real broken-image violation
- Timeout handling masks page errors
- Publish catches QA 500 incorrectly
- Fixture itself is edited contrary to invariants

## Integration Requirements

Critical for SID-07, SID-10 and DHI-07.

SAR-03 expands rule verification; SID-10 receives evidence.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-02` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06 QA/Publish. Title: Deterministic browser fixture handling and publish QA gate.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/core/detect_engine.py, services/qa-service/tests, services/publish-service/routers/publish.py, services/publish-service/tests, tests/e2e/test_versioned_publish.py.
Relevant functions/modules: detect_violations(), _run_axe(), _run_custom_checks(), _server_side_qa_passed_check(), publish().

Implement the following:
1. Reproduce fixture timeout with no external network.
2. Add a bounded, explicit resource policy or timeout handling that still records a finding.
3. Add regression tests for external-resource failure.
4. Rerun QA, publish and browser E2E.

Expected behavior: Prevent offline/external-resource hangs without weakening QA findings or publish fail-closed behavior. Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Blocking requests hides a real broken-image violation
- Timeout handling masks page errors
- Publish catches QA 500 incorrectly
- Fixture itself is edited contrary to invariants

Testing requirements:
- QA/publish service pytest suites
- RUN_BROWSER_PIPELINE=1 with approved browser channel

Acceptance criteria:
- Offline fixture run completes deterministically
- Broken/external resource violation remains visible
- Failed/ unavailable QA never uploads

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-02` owned by Sarvesh.
Title: Deterministic browser fixture handling and publish QA gate (module M05/M06 QA/Publish).

Inspect the implementation in these files:
- services/qa-service/core/detect_engine.py
- services/qa-service/tests
- services/publish-service/routers/publish.py
- services/publish-service/tests
- tests/e2e/test_versioned_publish.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA/publish service pytest suites
- RUN_BROWSER_PIPELINE=1 with approved browser channel

Acceptance criteria to verify:
- Offline fixture run completes deterministically
- Broken/external resource violation remains visible
- Failed/ unavailable QA never uploads

Failure modes to probe:
- Blocking requests hides a real broken-image violation
- Timeout handling masks page errors
- Publish catches QA 500 incorrectly
- Fixture itself is edited contrary to invariants

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Deterministic QA fixture handling
- Regression tests
- Verified publish gate matrix

## Acceptance Criteria

- Offline fixture run completes deterministically
- Broken/external resource violation remains visible
- Failed/ unavailable QA never uploads

## Testing Requirements

- QA/publish service pytest suites
- RUN_BROWSER_PIPELINE=1 with approved browser channel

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

## Saturday, 26 December 2026 — `SAR-03`

### Daily Objective

Verify all 19 current rules and decide whether expansion toward the abstract target is required now.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 26 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SAR-03` |
| Task title | QA rule coverage audit and decision on rule-count scope |
| Module | M05 QA |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.

1. Map rule IDs to implementation.
2. Confirm no rule is silently unimplemented.
3. Run fixture audits and group findings.
4. Record scope decision and expand only if explicitly required.

## Exact Relevant File Paths

- `data/constraint-rules`
- `services/qa-service/core/detect_engine.py`
- `services/qa-service/tests/unit/test_rules.py`
- `docs/results.md`

## Functions and Modules Involved

- `load_rules()`
- `_run_axe()`
- `_run_custom_checks()`
- `detect_violations()`

## Dependencies

- SAR-02

## Potential Failures to Check Before Starting

- Unknown custom check silently skipped
- Rule mapping duplicate
- Fixture network issue changes counts
- 19 vs 50 scope confusion

## Integration Requirements

Informs SID-11 release metrics and acceptance criteria.

SAR-04 validates repair and byte-identical publish.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-03` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05 QA. Title: QA rule coverage audit and decision on rule-count scope.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: data/constraint-rules, services/qa-service/core/detect_engine.py, services/qa-service/tests/unit/test_rules.py, docs/results.md.
Relevant functions/modules: load_rules(), _run_axe(), _run_custom_checks(), detect_violations().

Implement the following:
1. Map rule IDs to implementation.
2. Confirm no rule is silently unimplemented.
3. Run fixture audits and group findings.
4. Record scope decision and expand only if explicitly required.

Expected behavior: Verify all 19 current rules and decide whether expansion toward the abstract target is required now. Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Unknown custom check silently skipped
- Rule mapping duplicate
- Fixture network issue changes counts
- 19 vs 50 scope confusion

Testing requirements:
- python -m pytest tests -q from services/qa-service
- Direct detector run on good/bad fixtures

Acceptance criteria:
- All active rule files map to an implementation
- No unimplemented rule is counted as passing
- Rule-count gap is documented honestly

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-03` owned by Sarvesh.
Title: QA rule coverage audit and decision on rule-count scope (module M05 QA).

Inspect the implementation in these files:
- data/constraint-rules
- services/qa-service/core/detect_engine.py
- services/qa-service/tests/unit/test_rules.py
- docs/results.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/qa-service
- Direct detector run on good/bad fixtures

Acceptance criteria to verify:
- All active rule files map to an implementation
- No unimplemented rule is counted as passing
- Rule-count gap is documented honestly

Failure modes to probe:
- Unknown custom check silently skipped
- Rule mapping duplicate
- Fixture network issue changes counts
- 19 vs 50 scope confusion

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Rule coverage matrix
- Scope decision
- Finding totals by viewport and severity

## Acceptance Criteria

- All active rule files map to an implementation
- No unimplemented rule is counted as passing
- Rule-count gap is documented honestly

## Testing Requirements

- python -m pytest tests -q from services/qa-service
- Direct detector run on good/bad fixtures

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

## Monday, 28 December 2026 — `SAR-04`

### Daily Objective

Prove that only re-audited repairs are stored and that publish uploads the exact stored version.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 28 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 1 - Contracts and Core Stabilization |
| Task ID | `SAR-04` |
| Task title | Repair confirmation and byte-identical publication verification |
| Module | M05/M06 QA/Publish |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.

1. Run repair tests and inspect re-audit guard.
2. Test fact preservation and manual repair outcomes.
3. Verify repaired HTML gets a new stored version.
4. Compare uploaded bytes with audited artifact.

## Exact Relevant File Paths

- `services/qa-service/routers/qa.py`
- `services/qa-service/core/repair_engine.py`
- `services/qa-service/core/learn_engine.py`
- `services/publish-service/core/s3_uploader.py`
- `services/publish-service/tests/test_s3_uploader.py`

## Functions and Modules Involved

- `run_qa()`
- `repair_document()`
- `learn_patch()`
- `publish_storefront()`
- `upload_bundle()`

## Dependencies

- SAR-02
- SID-04

## Potential Failures to Check Before Starting

- Repair recheck count mismatch
- Learn writes failed patch
- S3 upload modifies bytes or metadata
- Stored version path collision

## Integration Requirements

M2 repair/publish checkpoint.

SAR-05 verifies SQLite history and publish configuration.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-04` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06 QA/Publish. Title: Repair confirmation and byte-identical publication verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/routers/qa.py, services/qa-service/core/repair_engine.py, services/qa-service/core/learn_engine.py, services/publish-service/core/s3_uploader.py, services/publish-service/tests/test_s3_uploader.py.
Relevant functions/modules: run_qa(), repair_document(), learn_patch(), publish_storefront(), upload_bundle().

Implement the following:
1. Run repair tests and inspect re-audit guard.
2. Test fact preservation and manual repair outcomes.
3. Verify repaired HTML gets a new stored version.
4. Compare uploaded bytes with audited artifact.

Expected behavior: Prove that only re-audited repairs are stored and that publish uploads the exact stored version. Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Repair recheck count mismatch
- Learn writes failed patch
- S3 upload modifies bytes or metadata
- Stored version path collision

Testing requirements:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria:
- Unconfirmed repairs are not counted
- Storefront facts are preserved
- Uploaded bytes equal audited bytes
- Failed QA never uploads

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-04` owned by Sarvesh.
Title: Repair confirmation and byte-identical publication verification (module M05/M06 QA/Publish).

Inspect the implementation in these files:
- services/qa-service/routers/qa.py
- services/qa-service/core/repair_engine.py
- services/qa-service/core/learn_engine.py
- services/publish-service/core/s3_uploader.py
- services/publish-service/tests/test_s3_uploader.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

Acceptance criteria to verify:
- Unconfirmed repairs are not counted
- Storefront facts are preserved
- Uploaded bytes equal audited bytes
- Failed QA never uploads

Failure modes to probe:
- Repair recheck count mismatch
- Learn writes failed patch
- S3 upload modifies bytes or metadata
- Stored version path collision

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Repair audit evidence
- Byte-identity test evidence
- Known repair limitations

## Acceptance Criteria

- Unconfirmed repairs are not counted
- Storefront facts are preserved
- Uploaded bytes equal audited bytes
- Failed QA never uploads

## Testing Requirements

- python -m pytest tests -q from services/qa-service
- python -m pytest tests -q from services/publish-service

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

## Tuesday, 29 December 2026 — `SAR-05`

### Daily Objective

Confirm persistence behavior and fail-closed publish configuration.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Tuesday, 29 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-05` |
| Task title | SORT/LEARN SQLite verification and publish configuration validation |
| Module | M05/M06 |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.

1. Run history/SORT/LEARN tests.
2. Inspect schema and write ownership.
3. Test missing publish environment configuration.
4. Record storage boundaries and failures.

## Exact Relevant File Paths

- `services/qa-service/core/history.py`
- `services/qa-service/core/sort_engine.py`
- `services/qa-service/core/learn_engine.py`
- `services/publish-service/core/s3_uploader.py`
- `services/publish-service/routers/publish.py`

## Functions and Modules Involved

- `rank_failure_risk()`
- `record_violations()`
- `recalled_patches()`
- `learn_patch()`
- `publish()`

## Dependencies

- SAR-04
- SID-06

## Potential Failures to Check Before Starting

- SQLite path not writable
- Concurrent writes lock database
- Missing PUBLISH_DOMAIN bypasses check
- Stale learned patch reused incorrectly

## Integration Requirements

Coordinates with Siddhesh's persistence scope decision.

SAR-06 confirms prefix isolation and invalidation behavior.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-05` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06. Title: SORT/LEARN SQLite verification and publish configuration validation.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/core/history.py, services/qa-service/core/sort_engine.py, services/qa-service/core/learn_engine.py, services/publish-service/core/s3_uploader.py, services/publish-service/routers/publish.py.
Relevant functions/modules: rank_failure_risk(), record_violations(), recalled_patches(), learn_patch(), publish().

Implement the following:
1. Run history/SORT/LEARN tests.
2. Inspect schema and write ownership.
3. Test missing publish environment configuration.
4. Record storage boundaries and failures.

Expected behavior: Confirm persistence behavior and fail-closed publish configuration. Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- SQLite path not writable
- Concurrent writes lock database
- Missing PUBLISH_DOMAIN bypasses check
- Stale learned patch reused incorrectly

Testing requirements:
- QA service pytest
- Publish service pytest
- Focused missing-config tests

Acceptance criteria:
- History failures do not crash QA
- Reuse only applies supported fixes
- Incomplete publish configuration fails closed

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-05` owned by Sarvesh.
Title: SORT/LEARN SQLite verification and publish configuration validation (module M05/M06).

Inspect the implementation in these files:
- services/qa-service/core/history.py
- services/qa-service/core/sort_engine.py
- services/qa-service/core/learn_engine.py
- services/publish-service/core/s3_uploader.py
- services/publish-service/routers/publish.py

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Focused missing-config tests

Acceptance criteria to verify:
- History failures do not crash QA
- Reuse only applies supported fixes
- Incomplete publish configuration fails closed

Failure modes to probe:
- SQLite path not writable
- Concurrent writes lock database
- Missing PUBLISH_DOMAIN bypasses check
- Stale learned patch reused incorrectly

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- SQLite persistence evidence
- Publish configuration test matrix

## Acceptance Criteria

- History failures do not crash QA
- Reuse only applies supported fixes
- Incomplete publish configuration fails closed

## Testing Requirements

- QA service pytest
- Publish service pytest
- Focused missing-config tests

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

## Wednesday, 30 December 2026 — `SAR-06`

### Daily Objective

Close the FAISS/CodeBERT decision and verify publish prefix/invalidation behavior without live AWS.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 30 December 2026 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-06` |
| Task title | Repair-learning scope decision and S3/CloudFront safety verification |
| Module | M05/M06 |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.

1. Review prefix and version validation tests.
2. Verify invalidation poll timeout and error handling.
3. Document that FAISS/CodeBERT is deferred unless scope changes.
4. Run publish tests.

## Exact Relevant File Paths

- `services/publish-service/core/s3_uploader.py`
- `services/publish-service/tests`
- `docs/DECISIONS.md`
- `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`

## Functions and Modules Involved

- `_storefront_key()`
- `upload_bundle()`
- `verify_prefix_isolation()`
- `invalidate_cloudfront()`
- `wait_for_invalidation()`
- `publish_storefront()`

## Dependencies

- SAR-05

## Potential Failures to Check Before Starting

- Invalidation times out after upload
- Bucket policy broader than expected
- CloudFront URL host mismatch
- Scope documents still claim FAISS

## Integration Requirements

Feeds publication acceptance criteria and SID-11.

SAR-07 executes live/stubbed publish evidence.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-06` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M05/M06. Title: Repair-learning scope decision and S3/CloudFront safety verification.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/publish-service/core/s3_uploader.py, services/publish-service/tests, docs/DECISIONS.md, VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md.
Relevant functions/modules: _storefront_key(), upload_bundle(), verify_prefix_isolation(), invalidate_cloudfront(), wait_for_invalidation(), publish_storefront().

Implement the following:
1. Review prefix and version validation tests.
2. Verify invalidation poll timeout and error handling.
3. Document that FAISS/CodeBERT is deferred unless scope changes.
4. Run publish tests.

Expected behavior: Close the FAISS/CodeBERT decision and verify publish prefix/invalidation behavior without live AWS. Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Invalidation times out after upload
- Bucket policy broader than expected
- CloudFront URL host mismatch
- Scope documents still claim FAISS

Testing requirements:
- python -m pytest tests -q from services/publish-service
- Relevant root security/e2e tests

Acceptance criteria:
- Only storefront prefix is public
- Traversal version IDs are rejected
- Polling failure does not report a false live success

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-06` owned by Sarvesh.
Title: Repair-learning scope decision and S3/CloudFront safety verification (module M05/M06).

Inspect the implementation in these files:
- services/publish-service/core/s3_uploader.py
- services/publish-service/tests
- docs/DECISIONS.md
- VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- python -m pytest tests -q from services/publish-service
- Relevant root security/e2e tests

Acceptance criteria to verify:
- Only storefront prefix is public
- Traversal version IDs are rejected
- Polling failure does not report a false live success

Failure modes to probe:
- Invalidation times out after upload
- Bucket policy broader than expected
- CloudFront URL host mismatch
- Scope documents still claim FAISS

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Learning-scope decision
- S3/CloudFront verification note
- Publish safety tests

## Acceptance Criteria

- Only storefront prefix is public
- Traversal version IDs are rejected
- Polling failure does not report a false live success

## Testing Requirements

- python -m pytest tests -q from services/publish-service
- Relevant root security/e2e tests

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

## Thursday, 31 December 2026 — `SAR-07`

### Daily Objective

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

---

## Friday, 1 January 2027 — `SAR-08`

### Daily Objective

Verify all five services are represented and containers meet the required runtime hardening.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Friday, 1 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 2 - Feature Completion and Integration Increment 1 |
| Task ID | `SAR-08` |
| Task title | Compose build/runtime and container hardening checks |
| Module | M10 Infrastructure |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.

1. Run docker compose config.
2. Check each service port, env, volume and health check.
3. Inspect Dockerfile user/workdir/dependencies.
4. Run build or start if daemon is available; otherwise log blocker.

## Exact Relevant File Paths

- `infra/docker/docker-compose.dev.yml`
- `services/asr-service/Dockerfile`
- `services/nlp-service/Dockerfile`
- `services/layout-service/Dockerfile`
- `services/qa-service/Dockerfile`
- `services/publish-service/Dockerfile`

## Functions and Modules Involved

- `Docker Compose service graph`
- `Health checks`
- `Shared volume mounts`

## Dependencies

- SID-04
- SID-06

## Potential Failures to Check Before Starting

- Docker daemon unavailable
- Container writes to read-only bundle mount
- Health check path/port mismatch
- QA browser libraries missing in image

## Integration Requirements

Supplies infrastructure evidence to SID-11.

SAR-09 validates Terraform and deployment configuration.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-08` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M10 Infrastructure. Title: Compose build/runtime and container hardening checks.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: infra/docker/docker-compose.dev.yml, services/asr-service/Dockerfile, services/nlp-service/Dockerfile, services/layout-service/Dockerfile, services/qa-service/Dockerfile, services/publish-service/Dockerfile.
Relevant functions/modules: Docker Compose service graph, Health checks, Shared volume mounts.

Implement the following:
1. Run docker compose config.
2. Check each service port, env, volume and health check.
3. Inspect Dockerfile user/workdir/dependencies.
4. Run build or start if daemon is available; otherwise log blocker.

Expected behavior: Verify all five services are represented and containers meet the required runtime hardening. Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Docker daemon unavailable
- Container writes to read-only bundle mount
- Health check path/port mismatch
- QA browser libraries missing in image

Testing requirements:
- docker compose -f infra/docker/docker-compose.dev.yml config
- docker compose build when available
- Service health checks when runnable

Acceptance criteria:
- Five services and ports match invariants
- Shared bundle volumes align with env paths
- Non-root runtime is verified
- Docker unavailability is recorded honestly

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-08` owned by Sarvesh.
Title: Compose build/runtime and container hardening checks (module M10 Infrastructure).

Inspect the implementation in these files:
- infra/docker/docker-compose.dev.yml
- services/asr-service/Dockerfile
- services/nlp-service/Dockerfile
- services/layout-service/Dockerfile
- services/qa-service/Dockerfile
- services/publish-service/Dockerfile

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- docker compose -f infra/docker/docker-compose.dev.yml config
- docker compose build when available
- Service health checks when runnable

Acceptance criteria to verify:
- Five services and ports match invariants
- Shared bundle volumes align with env paths
- Non-root runtime is verified
- Docker unavailability is recorded honestly

Failure modes to probe:
- Docker daemon unavailable
- Container writes to read-only bundle mount
- Health check path/port mismatch
- QA browser libraries missing in image

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Compose/container verification report
- Runtime blockers

## Acceptance Criteria

- Five services and ports match invariants
- Shared bundle volumes align with env paths
- Non-root runtime is verified
- Docker unavailability is recorded honestly

## Testing Requirements

- docker compose -f infra/docker/docker-compose.dev.yml config
- docker compose build when available
- Service health checks when runnable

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

## Saturday, 2 January 2027 — `SAR-09`

### Daily Objective

Validate private S3/CloudFront infrastructure and record the configuration needed for staging.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Saturday, 2 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `SAR-09` |
| Task title | Terraform plan and deployment configuration decision |
| Module | M10 Infrastructure |
| Priority | P1 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Inspect Terraform for private bucket, OAC, CloudFront, allowed methods and outputs; run fmt/validate/plan only if Terraform and variables are available; never run apply; record required domain/bucket/distribution env values.

1. Inspect resources against D-05 and publish URL scheme.
2. Run terraform fmt -check and validate/plan if installed.
3. Create env-variable checklist from outputs.
4. Record human approval requirement for apply.

## Exact Relevant File Paths

- `infra/terraform/s3_cloudfront.tf`
- `infra/terraform/variables.tf`
- `infra/terraform/main.tf`
- `infra/terraform/README.md`
- `infra/terraform/terraform.tfvars.example`

## Functions and Modules Involved

- `Terraform plan`
- `CloudFront OAC`
- `S3 bucket policy`

## Dependencies

- SAR-06
- SAR-08

## Potential Failures to Check Before Starting

- Terraform not installed
- AWS provider could not initialize
- Variable values absent
- Domain/certificate mismatch

## Integration Requirements

Feeds deployment runbook and staging decision.

SAR-11 uses checklist in staging/runbook work.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-09` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M10 Infrastructure. Title: Terraform plan and deployment configuration decision.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: infra/terraform/s3_cloudfront.tf, infra/terraform/variables.tf, infra/terraform/main.tf, infra/terraform/README.md, infra/terraform/terraform.tfvars.example.
Relevant functions/modules: Terraform plan, CloudFront OAC, S3 bucket policy.

Implement the following:
1. Inspect resources against D-05 and publish URL scheme.
2. Run terraform fmt -check and validate/plan if installed.
3. Create env-variable checklist from outputs.
4. Record human approval requirement for apply.

Expected behavior: Validate private S3/CloudFront infrastructure and record the configuration needed for staging. Inspect Terraform for private bucket, OAC, CloudFront, allowed methods and outputs; run fmt/validate/plan only if Terraform and variables are available; never run apply; record required domain/bucket/distribution env values.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Terraform not installed
- AWS provider could not initialize
- Variable values absent
- Domain/certificate mismatch

Testing requirements:
- terraform fmt -check -recursive
- terraform validate when initialized
- terraform plan without apply

Acceptance criteria:
- No apply is executed by an agent
- Private S3/OAC is confirmed
- Required human inputs are listed
- Plan/validate limitations are recorded

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-09` owned by Sarvesh.
Title: Terraform plan and deployment configuration decision (module M10 Infrastructure).

Inspect the implementation in these files:
- infra/terraform/s3_cloudfront.tf
- infra/terraform/variables.tf
- infra/terraform/main.tf
- infra/terraform/README.md
- infra/terraform/terraform.tfvars.example

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Inspect Terraform for private bucket, OAC, CloudFront, allowed methods and outputs; run fmt/validate/plan only if Terraform and variables are available; never run apply; record required domain/bucket/distribution env values.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- terraform fmt -check -recursive
- terraform validate when initialized
- terraform plan without apply

Acceptance criteria to verify:
- No apply is executed by an agent
- Private S3/OAC is confirmed
- Required human inputs are listed
- Plan/validate limitations are recorded

Failure modes to probe:
- Terraform not installed
- AWS provider could not initialize
- Variable values absent
- Domain/certificate mismatch

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Terraform validation/plan evidence or blocker
- Deployment configuration checklist

## Acceptance Criteria

- No apply is executed by an agent
- Private S3/OAC is confirmed
- Required human inputs are listed
- Plan/validate limitations are recorded

## Testing Requirements

- terraform fmt -check -recursive
- terraform validate when initialized
- terraform plan without apply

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

## Monday, 4 January 2027 — `SAR-10`

### Daily Objective

Re-run browser and failure checks after fixes and produce the final QA evidence package.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Monday, 4 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 3 - Hardening and Integration Increment 2 |
| Task ID | `SAR-10` |
| Task title | Integrated browser/failure-path verification and final QA report |
| Module | M09/M05 |
| Priority | P0 |
| Estimated effort | 7h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.

1. Run QA/publish unit and integration suites.
2. Run browser matrix and E2E with approved environment.
3. Repeat failed cases once and capture logs.
4. Record final QA report and blocker classification.

## Exact Relevant File Paths

- `tests/e2e/test_versioned_publish.py`
- `services/qa-service/tests`
- `services/publish-service/tests`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `detect_violations()`
- `repair_document()`
- `publish()`
- `Browser pipeline tests`

## Dependencies

- SID-07
- SID-09
- SAR-07
- DHI-07

## Potential Failures to Check Before Starting

- External network dependency remains
- Browser mismatch
- Intermittent timeout
- Late changes alter QA behavior

## Integration Requirements

M3 hardening gate with Siddhesh.

SAR-11 resolves carried QA/publish defects.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-10` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M09/M05. Title: Integrated browser/failure-path verification and final QA report.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: tests/e2e/test_versioned_publish.py, services/qa-service/tests, services/publish-service/tests, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: detect_violations(), repair_document(), publish(), Browser pipeline tests.

Implement the following:
1. Run QA/publish unit and integration suites.
2. Run browser matrix and E2E with approved environment.
3. Repeat failed cases once and capture logs.
4. Record final QA report and blocker classification.

Expected behavior: Re-run browser and failure checks after fixes and produce the final QA evidence package. Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- External network dependency remains
- Browser mismatch
- Intermittent timeout
- Late changes alter QA behavior

Testing requirements:
- QA service pytest
- Publish service pytest
- Browser E2E and matrix tests

Acceptance criteria:
- Pass/fail counts match commands
- Environment failures are distinct from product failures
- No critical violation is ignored by the no-critical gate

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-10` owned by Sarvesh.
Title: Integrated browser/failure-path verification and final QA report (module M09/M05).

Inspect the implementation in these files:
- tests/e2e/test_versioned_publish.py
- services/qa-service/tests
- services/publish-service/tests
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Browser E2E and matrix tests

Acceptance criteria to verify:
- Pass/fail counts match commands
- Environment failures are distinct from product failures
- No critical violation is ignored by the no-critical gate

Failure modes to probe:
- External network dependency remains
- Browser mismatch
- Intermittent timeout
- Late changes alter QA behavior

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final QA evidence package
- Updated blocker classifications

## Acceptance Criteria

- Pass/fail counts match commands
- Environment failures are distinct from product failures
- No critical violation is ignored by the no-critical gate

## Testing Requirements

- QA service pytest
- Publish service pytest
- Browser E2E and matrix tests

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

## Tuesday, 5 January 2027 — `SAR-11`

### Daily Objective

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

---

## Wednesday, 6 January 2027 — `SAR-12`

### Daily Objective

Confirm final QA, repair, publish gate and infrastructure readiness for handover.

## Assignment Summary

| Field | Value |
|---|---|
| Date | Wednesday, 6 January 2027 |
| Team member | Sarvesh |
| Technical track | QA, Repair, Publishing and Infrastructure Engineer |
| Project phase | Phase 5 - Final Verification and Handover |
| Task ID | `SAR-12` |
| Task title | Final QA/publish regression and release readiness confirmation |
| Module | M11 Release |
| Priority | P0 |
| Estimated effort | 6h |
| Status | NOT STARTED |

## Detailed Implementation Steps

Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.

1. Run QA and publish suites.
2. Run available browser E2E and Compose config check.
3. Verify repair and publication blockers unchanged.
4. Record final evidence and blockers.

## Exact Relevant File Paths

- `services/qa-service/tests`
- `services/publish-service/tests`
- `infra/docker/docker-compose.dev.yml`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

## Functions and Modules Involved

- `Final QA/publish regression`
- `Release readiness check`

## Dependencies

- SAR-11
- SID-11
- DHI-11
- AAY-11

## Potential Failures to Check Before Starting

- Environment prevents browser proof
- Live AWS not approved
- Final regression appears late

## Integration Requirements

M5 final release evidence.

Siddhesh records the final sign-off decision.

## DeepSeek Coding Prompt

Copy the following prompt into DeepSeek after inspecting the current working tree:

```text
You are implementing VoiceFront Store task `SAR-12` in repository `F:\VoiceFront-Store`.
Owner: Sarvesh. Module: M11 Release. Title: Final QA/publish regression and release readiness confirmation.

Project context: VoiceFront Store is a Flutter client plus five FastAPI services (ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005). Fixed routes, ports and shared schema must not change.
Inspect these files first: services/qa-service/tests, services/publish-service/tests, infra/docker/docker-compose.dev.yml, VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md.
Relevant functions/modules: Final QA/publish regression, Release readiness check.

Implement the following:
1. Run QA and publish suites.
2. Run available browser E2E and Compose config check.
3. Verify repair and publication blockers unchanged.
4. Record final evidence and blockers.

Expected behavior: Confirm final QA, repair, publish gate and infrastructure readiness for handover. Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.

Technical constraints:
- Read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before editing.
- Edit only this task's owned files; report a dependency instead of editing another owner's files without coordination.
- Preserve service independence, fixed ports/routes, schema SSOT, safe escaping, API-key scope and fail-closed behavior.
- Do not weaken, skip or delete tests; do not edit fixtures to make a test pass; do not commit or expose secrets.

Failure handling to verify:
- Environment prevents browser proof
- Live AWS not approved
- Final regression appears late

Testing requirements:
- QA service pytest
- Publish service pytest
- Browser E2E when environment permits
- Compose config validation

Acceptance criteria:
- All runnable checks have recorded outcomes
- No failed bundle can publish
- Unavailable live checks are explicit blockers

Expected output: implement the change, run the listed tests, and return: (1) files modified, (2) exact commands and results, (3) failures or findings, (4) blockers/carry-forward, (5) integration handoff notes. Do not claim success without evidence.
```

## Astra Testing Prompt

Copy the following prompt into Astra after the implementation is produced:

```text
Validate VoiceFront Store task `SAR-12` owned by Sarvesh.
Title: Final QA/publish regression and release readiness confirmation (module M11 Release).

Inspect the implementation in these files:
- services/qa-service/tests
- services/publish-service/tests
- infra/docker/docker-compose.dev.yml
- VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md

Validation steps:
1. Read `docs/INVARIANTS.md`, `docs/DECISIONS.md`, this task's steps, and the actual diff.
2. Verify the implementation against: Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.
3. Run the exact tests below and capture exit codes/results.
4. Check the listed failure modes and error-handling paths explicitly.
5. Check that no unrelated files, tests, fixtures, secrets or fixed contracts were changed.
6. Return PASS, FAIL or BLOCKED for every acceptance criterion with evidence.

Tests to run:
- QA service pytest
- Publish service pytest
- Browser E2E when environment permits
- Compose config validation

Acceptance criteria to verify:
- All runnable checks have recorded outcomes
- No failed bundle can publish
- Unavailable live checks are explicit blockers

Failure modes to probe:
- Environment prevents browser proof
- Live AWS not approved
- Final regression appears late

Report format: criterion-by-criterion PASS/FAIL/BLOCKED; commands and results; new failures; findings or decisions needed; blocker and carry-forward recommendations. Do not approve unverified claims.
```

## Expected Deliverables

- Final QA/publish evidence
- Release readiness note

## Acceptance Criteria

- All runnable checks have recorded outcomes
- No failed bundle can publish
- Unavailable live checks are explicit blockers

## Testing Requirements

- QA service pytest
- Publish service pytest
- Browser E2E when environment permits
- Compose config validation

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
