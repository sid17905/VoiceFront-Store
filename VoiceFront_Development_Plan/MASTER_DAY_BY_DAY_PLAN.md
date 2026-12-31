# VoiceFront Store — Master Day-by-Day Development Plan

**Planning start date:** Thursday, 24 December 2026  
**Plan window:** Thursday, 24 December 2026 to Wednesday, 6 January 2027  
**Generated from:** current `F:\VoiceFront-Store` working tree and current source code  
**Plan status:** Approved direction; all task execution statuses begin as `NOT STARTED`

## Project Overview

VoiceFront Store is a prompt-to-storefront pipeline for micro-retail shop owners. The implemented system has a Flutter client and five FastAPI services: ASR, NLP, layout, QA and publish. The current source is the implementation baseline; original abstract features that are absent or superseded are not represented as completed.

## Confirmed Team-to-Track Mapping

The user approved plan generation and delegated closely related role assignment. The user explicitly confirmed **Siddhesh as Integration Lead** on 24 December 2026.

| Team member | Assigned track | Primary modules |
|---|---|---|
| Siddhesh | Architecture, Contracts, Security, Integration and Release Lead | M00, M01, M08, M09, M11 |
| Aayush | Voice Input, ASR and NLP/Multilingual Extraction Engineer | M02, M03 |
| Dhiren | Layout Rendering and Flutter Client Engineer | M04, M07 |
| Sarvesh | QA, Repair, Publishing and Infrastructure Engineer | M05, M06, M10 |

## Scope Baseline for This Plan

- The Flutter application in `voicefront/` is the primary client. Empty `apps/web` and `apps/mobile` scaffolding is not restored in this release plan.
- English, Hindi and Marathi are supported for text/layout labels and fixtures where current code supports them. Live audio quality is claimed only for languages with measured licensed clips; otherwise it is an explicit blocker.
- Operator API-key protection on publish/scrape remains the release auth model. User accounts, roles and multi-tenancy are deferred and must not be described as implemented.
- Server-side shop/version database persistence is deferred. Actual storage is Flutter local JSON, filesystem bundles and QA SQLite history/patch reuse.
- SQLite verified-patch reuse remains the implemented LEARN mechanism. FAISS, CodeBERT, LLM repair, TF-IDF/kNN classification and Google Maps embedding are deferred optional research work.
- Approved-component mode may be enabled only after DHI-03/DHI-04 pass localization and matrix checks; otherwise monolithic category templates remain the safe default.
- Live S3/CloudFront execution requires human approval and credentials. Stubbed AWS integration tests are required even when live smoke tests are blocked.

## Development Objectives

- Establish a clean, evidenced baseline for the current VoiceFront Store working tree.
- Freeze and verify contracts, schema behavior, version lifecycle and error envelopes across all five services.
- Close high-impact ASR/NLP, layout/Flutter, QA/repair/publish and integration/CI gaps within the approved release scope.
- Prove integrated text, voice, QA, repair and publish-gate behavior with explicit failure-path evidence.
- Deliver an accurate release candidate, deployment/rollback runbook, limitation statement and final acceptance report.

## Scheduling Assumptions

- 12 planned working dates run from Thursday, 24 December 2026 through Wednesday, 6 January 2027; Sundays are rest days.
- Thursday, 24 December 2026 is the kickoff and baseline day and is assigned baseline/inventory effort before implementation begins.
- No public or institutional holiday was confirmed. Friday, 25 December 2026 and Friday, 1 January 2027 are treated as working days with compressed coordination; if unavailable, preserve task IDs and carry work forward using the rules in `TRACKING/PROGRESS_TRACKER.md`.
- Saturday, 26 December 2026 and Saturday, 2 January 2027 are integration/verification catch-up days.
- Planned effort values estimate focused engineering time, not elapsed availability. Any approved closure must be recorded in `TRACKING/CHANGE_LOG.md` and dependent sheets updated.

## Complete Project Timeline

| Date | Weekday | Phase | Milestone |
|---|---|---|---|
| 2026-12-24 | Wednesday | Phase 0 - Mobilization and Baseline | M0 baseline evidence established |
| 2026-12-25 | Thursday | Phase 1 - Contracts and Core Stabilization | — |
| 2026-12-26 | Friday | Phase 1 - Contracts and Core Stabilization | — |
| 2026-12-28 | Saturday | Phase 1 - Contracts and Core Stabilization | M1 core contracts and service increment |
| 2026-12-29 | Monday | Phase 2 - Feature Completion and Integration Increment 1 | — |
| 2026-12-30 | Tuesday | Phase 2 - Feature Completion and Integration Increment 1 | — |
| 2026-12-31 | Wednesday | Phase 2 - Feature Completion and Integration Increment 1 | M2 end-to-end text/voice path with browser QA gate |
| 2027-01-01 | Thursday | Phase 2 - Feature Completion and Integration Increment 1 | — |
| 2027-01-02 | Friday | Phase 3 - Hardening and Integration Increment 2 | M3 hardening checkpoint |
| 2027-01-04 | Saturday | Phase 3 - Hardening and Integration Increment 2 | — |
| 2027-01-05 | Monday | Phase 4 - Release Candidate and Staging | M4 release candidate and staging evidence |
| 2027-01-06 | Tuesday | Phase 5 - Final Verification and Handover | M5 release sign-off or explicit blocker list |

## Milestones and Deliverables

- **M0 — Baseline established (24 Dec 2026):** baseline test evidence, known blockers and ownership confirmed.
- **M1 — Core contracts and service increment (28 Dec 2026):** API contracts, localized component path, voice contract, QA fixture handling and browser QA gate verified.
- **M2 — End-to-end path and measurement checkpoint (31 Dec 2026):** text/voice integration, browser QA with approved browser, publish gate, failure propagation and measurement evidence.
- **M3 — Hardening checkpoint (2 Jan 2027):** Compose/container checks, Terraform/config readiness, voice/client integration and documentation reconciliation.
- **M4 — Release candidate and staging evidence (5 Jan 2027):** carry-forward defects addressed, metrics collected, runbook and staging decision completed.
- **M5 — Final verification and handover (6 Jan 2027):** final regression, rehearsal, acceptance report and explicit remaining blockers.

## Technical Dependencies

- SID-01 baseline → all tracks; SID-02/SID-03 contracts → Aayush, Dhiren and Sarvesh implementation.
- AAY-02 ASR contract → DHI-05 Flutter recording and AAY-05 multilingual normalization.
- AAY-03/AAY-06 extraction behavior → DHI-06 draft UX and DHI-07 version creation.
- SID-04 version lifecycle → DHI-07 QA/version UX and SAR-04/SAR-07 publish verification.
- SAR-02 deterministic browser QA → SID-10 browser E2E and DHI-07 QA result handling.
- SAR-04 repair/re-audit → SAR-05 SQLite reuse and SAR-07 browser publish/repair proof.
- DHI-07 client publish gating + SID-08 API-key verification + SAR-06 publish safety → integrated demo path.
- DHI-03/DHI-04 localized component-mode decision → SAR-07 QA matrix and Compose default decision.

## Individual Ownership and Merge Coordination

- Every scheduled task has exactly one directly accountable owner in the task ID and schedule.
- Siddhesh is Integration Lead and owns integration schedule, contract decisions, merge coordination, baseline/CI evidence and release sign-off.
- Aayush owns `services/asr-service/**` and `services/nlp-service/**` changes except shared schema files owned by Siddhesh.
- Dhiren owns `services/layout-service/**` and `voicefront/**` changes needed by scheduled tasks; shared contract changes go through Siddhesh.
- Sarvesh owns `services/qa-service/**`, `services/publish-service/**`, `infra/**` and their tests; Flutter changes are handed to Dhiren.
- Siddhesh owns `packages/schemas/**`, `packages/common_utils/**`, `.github/**`, integration tests and plan documentation unless explicitly delegated.
- If two owners need the same file, stop, record the overlap in `BLOCKER_LOG.md`, agree the exact change and merge order with Siddhesh, and assign one merge owner.
- No owner may rewrite another owner's unfinished task or alter acceptance criteria without a change-log entry.

## Calendar-Based Daily Schedule

### Thursday, 24 December 2026 — Phase 0 - Mobilization and Baseline

**Daily note:** Kickoff and baseline day; establish evidence and blockers before feature work begins.

#### Siddhesh — SID-01 — Baseline inventory and integration proof record

- **Date and weekday:** Thursday, 24 December 2026
- **Project phase:** Phase 0 - Mobilization and Baseline
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M00 Integration/Baseline
- **Priority / effort / status:** P0 / 2h / NOT STARTED

**Detailed implementation instructions:** Establish a reproducible baseline and list every dirty-tree dependency before integration work starts. Inspect git status, diff and untracked files; classify source changes versus generated files; run root and service test commands; record evidence without altering application behavior.

**Implementation steps:**
1. Run git status and summarize modified and untracked files.
2. Run the standard Python test suites and schema-drift proof.
3. Record commands, counts and environmental limitations in tracking documents.
4. Identify blockers affecting integration and notify affected owners.

**Files/modules involved:** `pytest.ini`, `docs/proofs.json`, `docs/results.md`, `scripts/verify_step.py`, `scripts/check_invariants.py`

**Functions/modules:** `scripts/verify_step.py --list`, `scripts/check_invariants.py --rule schema-drift`

**Dependencies:** None; this is the first task.

**Expected deliverables:** Baseline evidence in TRACKING/PROGRESS_TRACKER.md and CHANGE_LOG.md; Prioritized blocker list

**Testing requirements:** python -m pytest tests -q from repository root; python -m pytest tests -q from each service directory; python scripts/check_invariants.py --rule schema-drift

**Acceptance criteria:** Exact commands and results are recorded; Dirty-tree changes are classified; No secret value or .env content is recorded; Integration blockers are assigned an owner

**Integration/handoff:** Provides the integration baseline and known-blocker list to all tracks. SID-02 uses the baseline to audit contracts and integration boundaries.

#### Aayush — AAY-01 — ASR baseline, validation checks and mode audit

- **Date and weekday:** Thursday, 24 December 2026
- **Project phase:** Phase 0 - Mobilization and Baseline
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M02 ASR
- **Priority / effort / status:** P0 / 2h / NOT STARTED

**Detailed implementation instructions:** Verify the current ASR service baseline and record voice-path limitations without changing behavior. Inspect ASR routes, whisper engine and validation; run service tests; confirm live mode fails closed and simulator mode requires explicit configuration; record unavailable tooling.

**Implementation steps:**
1. Run ASR tests.
2. Inspect live/simulator mode branching and error mappings.
3. Check accepted formats, magic bytes and 25 MB cap.
4. Record baseline evidence and blockers.

**Files/modules involved:** `services/asr-service/main.py`, `services/asr-service/routers/transcribe.py`, `services/asr-service/core/whisper_engine.py`, `services/asr-service/core/validation.py`, `services/asr-service/tests`

**Functions/modules:** `transcribe_audio_endpoint()`, `transcribe_audio()`, `validate_audio_upload()`, `validate_audio_content()`

**Dependencies:** SID-01

**Expected deliverables:** ASR baseline note; List of verified limitations; Initial blocker entries

**Testing requirements:** python -m pytest tests -q from services/asr-service

**Acceptance criteria:** All existing ASR tests pass or failures are logged; Mode behavior is documented; No simulator transcript is accepted as live evidence

**Integration/handoff:** Provides baseline to voice integration work. AAY-02 uses confirmed mode behavior.

#### Dhiren — DHI-01 — Layout and Flutter baseline verification

- **Date and weekday:** Thursday, 24 December 2026
- **Project phase:** Phase 0 - Mobilization and Baseline
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M04/M07 Baseline
- **Priority / effort / status:** P0 / 2h / NOT STARTED

**Detailed implementation instructions:** Confirm the current rendering and client baseline and identify environment limitations. Run layout tests; inspect Flutter service calls and screen flow; check whether Flutter tooling is available; render a sample spec if possible and record results without changing feature behavior.

**Implementation steps:**
1. Run layout service tests.
2. Inspect Flutter entry and backend calls.
3. Check Flutter analyze/test availability.
4. Record baseline and blockers.

**Files/modules involved:** `services/layout-service/tests`, `voicefront/lib/services/voicefront_backend_service.dart`, `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/screens/draft_screen.dart`, `voicefront/test/widget_test.dart`

**Functions/modules:** `render()`, `generate_layout()`, `VoiceFrontBackendService`

**Dependencies:** SID-01

**Expected deliverables:** Layout/Flutter baseline note; Blockers for missing tooling or browser

**Testing requirements:** python -m pytest tests -q from services/layout-service; flutter test when available; flutter analyze when available

**Acceptance criteria:** Baseline is measured; Toolchain limitations are explicit; No source behavior is changed on day one

**Integration/handoff:** Provides client/rendering baseline to integration track. DHI-02 verifies the text flow against the API contract.

#### Sarvesh — SAR-01 — QA/publish baseline and browser dependency diagnosis

- **Date and weekday:** Thursday, 24 December 2026
- **Project phase:** Phase 0 - Mobilization and Baseline
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05/M06 Baseline
- **Priority / effort / status:** P0 / 2h / NOT STARTED

**Detailed implementation instructions:** Record QA and publish baseline, including the exact browser/axe requirements. Run QA and publish suites; inspect Playwright, Chrome channel and axe-core paths; reproduce browser availability transparently and record environment versus product failures.

**Implementation steps:**
1. Run QA and publish service tests.
2. Check axe-core and browser availability.
3. Record the documented QA_CHROMIUM_CHANNEL path.
4. Log baseline blockers.

**Files/modules involved:** `services/qa-service/tests`, `services/publish-service/tests`, `services/qa-service/core/detect_engine.py`, `tests/e2e/test_versioned_publish.py`, `data/seed/rendered_bundles`

**Functions/modules:** `detect_violations()`, `publish()`, `_server_side_qa_passed_check()`

**Dependencies:** SID-01

**Expected deliverables:** QA/publish baseline note; Browser dependency blocker list

**Testing requirements:** python -m pytest tests -q from services/qa-service; python -m pytest tests -q from services/publish-service

**Acceptance criteria:** Tests and environment prerequisites are separated; No browser failure is hidden; No fixture or test assertion is weakened

**Integration/handoff:** Supplies QA/publish baseline to integration track. SAR-02 fixes deterministic fixture execution and verifies publish gate.

### Friday, 25 December 2026 — Phase 1 - Contracts and Core Stabilization

**Daily note:** First full implementation day.

#### Siddhesh — SID-02 — Audit shared contracts and standard error envelopes

- **Date and weekday:** Friday, 25 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M01 Contracts
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Confirm that every service follows the shared schema, request headers and error shape before dependent work proceeds. Compare all routers and schemas with INTEGRATION/API_CONTRACTS.md; inspect error handlers in common_utils/service_app.py; update contracts or code only for verified mismatches.

**Implementation steps:**
1. List each public route and compare its actual model with the contract.
2. Check success headers such as X-Request-ID and X-Storefront-Version.
3. Check 400/401/404/409/413/422/429/500/502/503 error formats.
4. Record mismatches and either fix them with tests or log a blocker.

**Files/modules involved:** `packages/schemas/entity_types.py`, `packages/common_utils/service_app.py`, `services/asr-service/routers/transcribe.py`, `services/nlp-service/routers/extract.py`, `services/layout-service/routers/generate.py`, `services/qa-service/routers/qa.py`, `services/publish-service/routers/publish.py`, `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md`

**Functions/modules:** `create_app()`, `VoiceStorefrontError`, `NlpExtractResponse`, `QaRunResponse`, `PublishResponse`

**Dependencies:** SID-01

**Expected deliverables:** Updated API_CONTRACTS.md; Contract mismatch list; Focused tests for any corrected contract

**Testing requirements:** python -m pytest tests/contract -q; python -m pytest tests -q

**Acceptance criteria:** All five services are covered; Every mismatch has a fix or blocker entry; Fixed routes retain their invariant paths

**Integration/handoff:** Freezes the interfaces used by Aayush, Dhiren and Sarvesh. Dependencies hand off to SID-03, AAY-02 and DHI-02.

#### Aayush — AAY-02 — Align language selection, detected-language reporting and normalization

- **Date and weekday:** Friday, 25 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M02 ASR
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Make the ASR request/response language behavior consistent with the Flutter client and approved locale scope. Review optional language input, Whisper detected language mapping and transcript normalization; add focused tests for English/Hindi/Marathi language tags and numeric/currency normalization.

**Implementation steps:**
1. Trace Flutter language field into ASR.
2. Verify detected-language fallback and language-name mapping.
3. Test Devanagari digit and currency normalization.
4. Run service tests and record scope limitations.

**Files/modules involved:** `services/asr-service/routers/transcribe.py`, `services/asr-service/core/whisper_engine.py`, `services/asr-service/core/normalize.py`, `services/asr-service/tests`

**Functions/modules:** `_live_call()`, `normalize_transcript()`, `TranscriptionResponse`, `detect_language()`

**Dependencies:** SID-02; AAY-01

**Expected deliverables:** Aligned language handling; Focused ASR tests; Documented multilingual limitations

**Testing requirements:** python -m pytest tests -q from services/asr-service

**Acceptance criteria:** Client/accepted language values are handled consistently; Detected language is returned honestly; Normalization tests cover currency and Unicode digits

**Integration/handoff:** Required by Dhiren's client voice flow and Siddhesh's API contract. AAY-05 builds multilingual behavior on this contract.

#### Dhiren — DHI-02 — Flutter text flow and rendering contract verification

- **Date and weekday:** Friday, 25 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07 Flutter
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify chat -> NLP -> draft edit -> layout -> QA -> preview behavior matches the service contracts. Trace the client call chain, inspect request/response decoding and fix clear contract or error-handling defects without changing service-owned files.

**Implementation steps:**
1. Verify JSON payloads and response fields against API_CONTRACTS.md.
2. Inspect version header handling and QA repaired revision handling.
3. Run Flutter tests/analyze if available.
4. Fix client defects and log blockers.

**Files/modules involved:** `voicefront/lib/services/voicefront_backend_service.dart`, `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/screens/draft_screen.dart`, `voicefront/lib/screens/webview_screen.dart`, `voicefront/test/widget_test.dart`

**Functions/modules:** `extractStorefront()`, `generateLayout()`, `runQa()`, `_send()`, `_render()`, `_audit()`

**Dependencies:** SID-02; DHI-01

**Expected deliverables:** Verified client contract flow; Flutter fixes or blocker list; Updated tests

**Testing requirements:** flutter analyze; flutter test; Focused Dart static inspection

**Acceptance criteria:** Client requests match service contracts; Version headers are handled correctly; Non-200 responses are surfaced honestly

**Integration/handoff:** Uses integration contracts and feeds APP integration checks. DHI-03 starts localized layout work.

#### Sarvesh — SAR-02 — Deterministic browser fixture handling and publish QA gate

- **Date and weekday:** Friday, 25 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05/M06 QA/Publish
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Prevent offline/external-resource hangs without weakening QA findings or publish fail-closed behavior. Inspect page load/wait behavior around fixture HTML; route or bound external requests safely while preserving broken-image/error detection; verify publish returns 409 for failed QA, 502 when QA is unavailable and never uploads.

**Implementation steps:**
1. Reproduce fixture timeout with no external network.
2. Add a bounded, explicit resource policy or timeout handling that still records a finding.
3. Add regression tests for external-resource failure.
4. Rerun QA, publish and browser E2E.

**Files/modules involved:** `services/qa-service/core/detect_engine.py`, `services/qa-service/tests`, `services/publish-service/routers/publish.py`, `services/publish-service/tests`, `tests/e2e/test_versioned_publish.py`

**Functions/modules:** `detect_violations()`, `_run_axe()`, `_run_custom_checks()`, `_server_side_qa_passed_check()`, `publish()`

**Dependencies:** SAR-01

**Expected deliverables:** Deterministic QA fixture handling; Regression tests; Verified publish gate matrix

**Testing requirements:** QA/publish service pytest suites; RUN_BROWSER_PIPELINE=1 with approved browser channel

**Acceptance criteria:** Offline fixture run completes deterministically; Broken/external resource violation remains visible; Failed/ unavailable QA never uploads

**Integration/handoff:** Critical for SID-07, SID-10 and DHI-07. SAR-03 expands rule verification; SID-10 receives evidence.

### Saturday, 26 December 2026 — Phase 1 - Contracts and Core Stabilization

**Daily note:** No holiday was confirmed; treat as a working day with a compressed integration window.

#### Siddhesh — SID-03 — Resolve optional fields and strengthen contract tests

- **Date and weekday:** Saturday, 26 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M01 Contracts
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Prevent misleading request fields and ensure contract tests cover negative cases. Audit shop_id and optional request fields; document whether they are ignored, persisted or rejected; add focused tests for empty prompts, invalid versions and structured invalid_fields.

**Implementation steps:**
1. Trace shop_id from Flutter through ASR/NLP and confirm whether it has behavior.
2. Record the approved behavior in the contract and change log.
3. Add negative-path contract tests where coverage is missing.
4. Run root and relevant service suites.

**Files/modules involved:** `services/nlp-service/routers/extract.py`, `services/asr-service/routers/transcribe.py`, `tests/contract`, `docs/procedure/api_contracts.md`, `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md`

**Functions/modules:** `extract_nlp_metadata()`, `transcribe_audio_endpoint()`, `validate_storefront_spec()`

**Dependencies:** SID-02

**Expected deliverables:** Documented optional-field behavior; Additional contract tests; Change-log entry

**Testing requirements:** python -m pytest tests/contract -q; python -m pytest services/nlp-service/tests -q

**Acceptance criteria:** Unused fields are documented or fixed; Negative-path tests pass; No private API route or schema source-of-truth is changed

**Integration/handoff:** Prevents client/backend assumptions from diverging. Dhiren uses confirmed response shapes in DHI-02 and DHI-06.

#### Aayush — AAY-03 — Live extraction audit and structured invalid fields

- **Date and weekday:** Saturday, 26 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M03 NLP
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify live and fallback extraction behavior, retry logic and limited correction UX. Inspect Groq extraction, JSON repair loop, fact-grounding checks and invalid_fields; exercise empty, long, malformed and unsupported prompts; fix verified issue handling without weakening tests.

**Implementation steps:**
1. Run NLP tests and gold-set test with output.
2. Inspect correction loop and fallback conditions.
3. Verify invalid_fields shape and reasons.
4. Fix defects or log blockers and rerun tests.

**Files/modules involved:** `services/nlp-service/core/schema_builder.py`, `services/nlp-service/core/schema_validator.py`, `services/nlp-service/routers/extract.py`, `services/nlp-service/tests`

**Functions/modules:** `extract_storefront_spec()`, `validate_storefront_spec()`, `_check_model_facts()`, `extract_nlp_metadata()`

**Dependencies:** SID-02; SID-03

**Expected deliverables:** Verified extraction flow; Structured invalid-field evidence; Updated NLP test results

**Testing requirements:** python -m pytest tests -q from services/nlp-service

**Acceptance criteria:** All NLP tests pass; Invalid fields have field and reason; No direct Groq call exists outside the shared client; No test threshold is weakened

**Integration/handoff:** Consumes confirmed API contract and feeds layout/client. AAY-04 and AAY-06 extend tests and multilingual coverage.

#### Dhiren — DHI-03 — Complete localized approved-component rendering

- **Date and weekday:** Saturday, 26 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M04 Layout
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Ensure component-library rendering respects the requested locale instead of hardcoding English. Extend render_components() to receive/build the correct locale context, pass locale from the router where appropriate, add regression tests for localized component output and fallback safety.

**Implementation steps:**
1. Confirm current hardcoded lang behavior.
2. Add locale support without changing safe escaping or component choice.
3. Add tests for en/hi/mr component pages.
4. Run layout tests and saferender checks.

**Files/modules involved:** `services/layout-service/core/renderer.py`, `services/layout-service/routers/generate.py`, `services/layout-service/tests/test_components.py`, `services/layout-service/tests/test_render.py`

**Functions/modules:** `render_components()`, `_build_context()`, `generate_layout()`, `pick_components()`

**Dependencies:** DHI-01

**Expected deliverables:** Localized component renderer; Component locale tests; No regression in monolithic templates

**Testing requirements:** python -m pytest tests -q from services/layout-service; python -m pytest tests/layout -q from repository root

**Acceptance criteria:** Component output declares the requested supported locale; Escaping remains safe; Missing component variants still fall back; Existing tests remain intact

**Integration/handoff:** Needed by Dhiren's matrix and Sarvesh's QA checks. DHI-04 decides whether component mode is enabled and runs the matrix.

#### Sarvesh — SAR-03 — QA rule coverage audit and decision on rule-count scope

- **Date and weekday:** Saturday, 26 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05 QA
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify all 19 current rules and decide whether expansion toward the abstract target is required now. Map every constraint-rule JSON to axe-core or custom implementation; inspect severity and viewport behavior; run detector on fixtures; record whether the release scope remains 19 rules or expands.

**Implementation steps:**
1. Map rule IDs to implementation.
2. Confirm no rule is silently unimplemented.
3. Run fixture audits and group findings.
4. Record scope decision and expand only if explicitly required.

**Files/modules involved:** `data/constraint-rules`, `services/qa-service/core/detect_engine.py`, `services/qa-service/tests/unit/test_rules.py`, `docs/results.md`

**Functions/modules:** `load_rules()`, `_run_axe()`, `_run_custom_checks()`, `detect_violations()`

**Dependencies:** SAR-02

**Expected deliverables:** Rule coverage matrix; Scope decision; Finding totals by viewport and severity

**Testing requirements:** python -m pytest tests -q from services/qa-service; Direct detector run on good/bad fixtures

**Acceptance criteria:** All active rule files map to an implementation; No unimplemented rule is counted as passing; Rule-count gap is documented honestly

**Integration/handoff:** Informs SID-11 release metrics and acceptance criteria. SAR-04 validates repair and byte-identical publish.

### Monday, 28 December 2026 — Phase 1 - Contracts and Core Stabilization

**Daily note:** Saturday integration and verification day.

#### Siddhesh — SID-04 — Artifact lifecycle and integrated service health checkpoint

- **Date and weekday:** Monday, 28 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M01/M09 Integration
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify the layout-to-QA-to-publish version lifecycle and start all five services in one integration increment. Document the generated/repaired bundle directories and version headers; start Compose or isolated service processes; verify health endpoints and a text pipeline using offline fallback.

**Implementation steps:**
1. Confirm layout writes immutable HTML and returns a UUID version.
2. Confirm QA reads generated bundles and stores repaired revisions separately.
3. Confirm publish loads the exact stored version and performs fresh QA.
4. Start services, check /health and record integration evidence.

**Files/modules involved:** `packages/common_utils/bundles.py`, `services/layout-service/main.py`, `services/qa-service/main.py`, `services/publish-service/main.py`, `infra/docker/docker-compose.dev.yml`, `VoiceFront_Development_Plan/INTEGRATION/DEPENDENCY_TRACKER.md`

**Functions/modules:** `store_bundle()`, `load_bundle()`, `create_app()`, `X-Storefront-Version`

**Dependencies:** SID-01; SID-02

**Expected deliverables:** Lifecycle diagram in plan docs; Health-check evidence; M1 integration checkpoint report

**Testing requirements:** docker compose -f infra/docker/docker-compose.dev.yml config; GET /health on ports 8001-8005; Offline text pipeline smoke test

**Acceptance criteria:** All five health endpoints respond; Version headers and bundle paths agree; No service imports another service directly; M1 evidence is recorded

**Integration/handoff:** M1 checkpoint; aligns version handling for Sarvesh and Dhiren. Aayush, Dhiren and Sarvesh continue on the verified version contract.

#### Aayush — AAY-04 — NLP edge-case tests and evaluation dataset baseline

- **Date and weekday:** Monday, 28 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M03 NLP
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Make extraction behavior measurable and protect failure paths before integration. Add tests for prompt boundaries, malformed model output, upstream exception, correction retry and no-marker shop names; validate multilingual fixture loading and evaluation script dependencies.

**Implementation steps:**
1. Identify untested failure paths.
2. Add or refine tests without weakening existing assertions.
3. Run evaluator in available mode and record its result.
4. Record any missing live credentials or clips.

**Files/modules involved:** `services/nlp-service/tests`, `scripts/evaluate_multilingual.py`, `data/seed/storefront_specs/gold/prompts.json`, `data/seed/storefront_specs/multilingual.json`

**Functions/modules:** `test_gold_set_extraction()`, `measure_text()`, `score()`

**Dependencies:** AAY-03

**Expected deliverables:** New NLP edge-case tests; Baseline evaluation evidence; Dataset limitations note

**Testing requirements:** python -m pytest tests -q from services/nlp-service; python scripts/evaluate_multilingual.py --help or documented offline run

**Acceptance criteria:** Tests cover at least one upstream failure and one malformed-output path; Existing tests remain intact; Evaluation results identify mode and input set

**Integration/handoff:** Provides measurement baseline for SID-11 and AAY-07. AAY-06 uses fixtures for multilingual fallback checks.

#### Dhiren — DHI-04 — Component-mode decision and full layout matrix

- **Date and weekday:** Monday, 28 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M04 Layout
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Validate all categories and locales in both supported rendering paths and record the deployment-mode decision. Run monolithic and component-mode renders for five categories and three locales; inspect labels, prices, WhatsApp links, JSON-LD and 84 approved component variants; document default mode recommendation.

**Implementation steps:**
1. Run category x locale rendering matrix.
2. Validate required links and JSON-LD.
3. Count and group approved variants by section/category.
4. Record whether LAYOUT_APPROVED_COMPONENTS should remain 0 or become 1.

**Files/modules involved:** `services/layout-service/core/component_picker.py`, `services/layout-service/core/renderer.py`, `services/layout-service/templates`, `data/component-library`, `infra/docker/docker-compose.dev.yml`

**Functions/modules:** `pick_components()`, `has_components()`, `render()`, `render_components()`

**Dependencies:** DHI-03

**Expected deliverables:** Layout matrix result; Component inventory; Deployment-mode recommendation

**Testing requirements:** python -m pytest tests -q from services/layout-service; Local render matrix script using public renderer functions

**Acceptance criteria:** All 15 category/locale combinations render; Each category has approved variants for all four sections; Decision is recorded in change/blocker log

**Integration/handoff:** M1 checkpoint; informs Compose default and Sarvesh QA. SAR-03 and SAR-07 use both rendering modes in QA.

#### Sarvesh — SAR-04 — Repair confirmation and byte-identical publication verification

- **Date and weekday:** Monday, 28 December 2026
- **Project phase:** Phase 1 - Contracts and Core Stabilization
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05/M06 QA/Publish
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Prove that only re-audited repairs are stored and that publish uploads the exact stored version. Test deterministic repairs, fact preservation, failed repair rejection, repaired bundle version header and byte identity between layout/QA artifact and S3 upload using stubbed AWS; keep unsupported repairs manual.

**Implementation steps:**
1. Run repair tests and inspect re-audit guard.
2. Test fact preservation and manual repair outcomes.
3. Verify repaired HTML gets a new stored version.
4. Compare uploaded bytes with audited artifact.

**Files/modules involved:** `services/qa-service/routers/qa.py`, `services/qa-service/core/repair_engine.py`, `services/qa-service/core/learn_engine.py`, `services/publish-service/core/s3_uploader.py`, `services/publish-service/tests/test_s3_uploader.py`

**Functions/modules:** `run_qa()`, `repair_document()`, `learn_patch()`, `publish_storefront()`, `upload_bundle()`

**Dependencies:** SAR-02; SID-04

**Expected deliverables:** Repair audit evidence; Byte-identity test evidence; Known repair limitations

**Testing requirements:** python -m pytest tests -q from services/qa-service; python -m pytest tests -q from services/publish-service

**Acceptance criteria:** Unconfirmed repairs are not counted; Storefront facts are preserved; Uploaded bytes equal audited bytes; Failed QA never uploads

**Integration/handoff:** M2 repair/publish checkpoint. SAR-05 verifies SQLite history and publish configuration.

### Tuesday, 29 December 2026 — Phase 2 - Feature Completion and Integration Increment 1

**Daily note:** Begin cross-module integration.

#### Siddhesh — SID-05 — Security/auth scope and production fail-closed verification

- **Date and weekday:** Tuesday, 29 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M08 Security
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Confirm API-key scope, production behavior, rate limits and body caps without inventing user authentication. Verify publish and scrape API-key dependencies, dev/production behavior, rate limits and body caps; record that end-user auth and multi-tenancy are deferred if no owner decision changes scope.

**Implementation steps:**
1. Review environment-driven auth behavior and test missing/invalid keys.
2. Test 413 body caps and 429 rate limits for key routes.
3. Verify production without INTERNAL_API_KEY fails closed.
4. Record scope decisions and residual risks.

**Files/modules involved:** `packages/common_utils/security.py`, `services/publish-service/routers/publish.py`, `services/layout-service/routers/scrape.py`, `tests/security`, `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`

**Functions/modules:** `require_api_key()`, `SecurityMiddleware`, `RateLimiter`

**Dependencies:** SID-02

**Expected deliverables:** Security verification note; Updated architecture limitation statement; Failures or decisions in blocker/change logs

**Testing requirements:** python -m pytest tests/security -q; Focused publish/scrape unauthorized tests

**Acceptance criteria:** Protected routes accept valid keys and reject invalid keys; Production misconfiguration fails closed; No user-auth claim is made

**Integration/handoff:** Defines publication authority used by Dhiren and Sarvesh. SAR-05 and DHI-08 use the verified auth behavior.

#### Aayush — AAY-05 — Multilingual normalization, simulator and explicit failure behavior

- **Date and weekday:** Tuesday, 29 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M02 ASR
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Complete only the multilingual ASR behavior that can be supported honestly by the current service and approved scope. Implement or document Devanagari/currency normalization, keep IndicLID/IndicXlit as explicit limitations unless approved, verify simulator warnings and confirm upstream failures produce 503.

**Implementation steps:**
1. Review unused multilingual stubs and remove misleading claims from service behavior.
2. Implement small deterministic normalization improvements if tests justify them.
3. Verify simulator warning and mode field.
4. Run tests.

**Files/modules involved:** `services/asr-service/core/normalize.py`, `services/asr-service/core/multilingual_asr.py`, `services/asr-service/core/language_detect.py`, `services/asr-service/core/whisper_engine.py`, `services/asr-service/tests`

**Functions/modules:** `normalize_transcript()`, `detect_language()`, `transliterate_text()`, `_simulator_response()`

**Dependencies:** AAY-02

**Expected deliverables:** Deterministic normalization behavior; Explicit limitation record; ASR tests

**Testing requirements:** python -m pytest tests -q from services/asr-service

**Acceptance criteria:** Simulator cannot run accidentally in live mode; Normalization does not invent facts; Unsupported multilingual components are documented

**Integration/handoff:** Coordinates with SID-09 voice integration. AAY-07 benchmarks the finalized fallback/live behavior.

#### Dhiren — DHI-05 — Android voice flow and unsupported-platform behavior

- **Date and weekday:** Tuesday, 29 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07 Flutter
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Validate Android recording through ASR and ensure unsupported platforms fail clearly rather than silently. Inspect MethodChannel recorder and Android code; trace permission denial, recording limit, stop/empty recording and 503 behavior; add platform capability UX or clear error messages without pretending other platforms record.

**Implementation steps:**
1. Trace start/stop channel calls and WAV construction.
2. Verify permission and error paths.
3. Confirm unsupported platforms show an actionable notice.
4. Coordinate backend checks with Aayush.

**Files/modules involved:** `voicefront/lib/screens/chat_screen.dart`, `voicefront/android/app/src/main/kotlin/com/voicefront/voicefront/MainActivity.kt`, `voicefront/android/app/src/main/AndroidManifest.xml`, `voicefront/lib/services/voicefront_backend_service.dart`

**Functions/modules:** `_record()`, `_finishRecording()`, `VoiceFrontBackendService.transcribe()`, `MainActivity.startRecording()`, `MainActivity.stopRecording()`

**Dependencies:** AAY-02; AAY-05; DHI-02

**Expected deliverables:** Voice-flow verification note; Client error-handling fixes; Documented platform limitation

**Testing requirements:** flutter analyze when available; flutter test when available; Android build or device manual test when available

**Acceptance criteria:** Android path produces a valid WAV request; Permission denial is explained; Unsupported recording platforms do not claim success

**Integration/handoff:** Voice integration with Aayush and Siddhesh. SID-09 records voice integration evidence.

#### Sarvesh — SAR-05 — SORT/LEARN SQLite verification and publish configuration validation

- **Date and weekday:** Tuesday, 29 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05/M06
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Confirm persistence behavior and fail-closed publish configuration. Review QA history and verified patch tables, test ranking/reuse/corrupt database handling, and verify missing domain/bucket/distribution/region configuration rejects publication safely.

**Implementation steps:**
1. Run history/SORT/LEARN tests.
2. Inspect schema and write ownership.
3. Test missing publish environment configuration.
4. Record storage boundaries and failures.

**Files/modules involved:** `services/qa-service/core/history.py`, `services/qa-service/core/sort_engine.py`, `services/qa-service/core/learn_engine.py`, `services/publish-service/core/s3_uploader.py`, `services/publish-service/routers/publish.py`

**Functions/modules:** `rank_failure_risk()`, `record_violations()`, `recalled_patches()`, `learn_patch()`, `publish()`

**Dependencies:** SAR-04; SID-06

**Expected deliverables:** SQLite persistence evidence; Publish configuration test matrix

**Testing requirements:** QA service pytest; Publish service pytest; Focused missing-config tests

**Acceptance criteria:** History failures do not crash QA; Reuse only applies supported fixes; Incomplete publish configuration fails closed

**Integration/handoff:** Coordinates with Siddhesh's persistence scope decision. SAR-06 confirms prefix isolation and invalidation behavior.

### Wednesday, 30 December 2026 — Phase 2 - Feature Completion and Integration Increment 1

**Daily note:** Continue multilingual, persistence-decision and client work.

#### Siddhesh — SID-06 — Persistence decision and unused-helper closure

- **Date and weekday:** Wednesday, 30 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M08 Data/Security
- **Priority / effort / status:** P1 / 5h / NOT STARTED

**Detailed implementation instructions:** Close the gap between placeholder database/auth/tenant helpers and the actual runtime data model. Inspect SQLAlchemy, JWT and tenant helpers; confirm whether server-side shop persistence is in scope for this release; document the decision and prevent documentation from implying unused storage exists.

**Implementation steps:**
1. List all imports/usages of each helper.
2. Record the release decision: defer user accounts/server DB unless explicitly requested.
3. Document actual storage: Flutter local JSON, filesystem bundles and QA SQLite.
4. Add blocker/decision entry if the scope must change.

**Files/modules involved:** `packages/common_utils/database.py`, `packages/common_utils/auth.py`, `packages/common_utils/tenant.py`, `README.md`, `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`

**Functions/modules:** `init_db()`, `StorefrontModel`, `create_access_token()`, `get_tenant_branding()`

**Dependencies:** SID-05

**Expected deliverables:** Documented persistence scope; Accurate architecture overview; Decision log entry

**Testing requirements:** Repository-wide import/search check for database/auth/tenant helpers

**Acceptance criteria:** No documentation claims unimplemented persistence; Scope decision is explicit; No unused code is deleted without approval

**Integration/handoff:** Prevents false integration assumptions in Flutter and publish. DHI-07 and SAR-05 follow the documented storage boundaries.

#### Aayush — AAY-06 — Fallback multilingual extraction and fixture evaluation

- **Date and weekday:** Wednesday, 30 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M03 NLP
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify fallback extraction for English, Hindi and Marathi text briefs and correct clear defects. Run multilingual fixture cases through extraction; inspect category, shop, one product, price, city, hours and contact; fix deterministic parsing gaps without changing the shared schema.

**Implementation steps:**
1. Run offline multilingual evaluation and capture per-case results.
2. Identify repeated failures by locale.
3. Fix fallback logic with tests.
4. Rerun gold and multilingual checks.

**Files/modules involved:** `services/nlp-service/core/schema_builder.py`, `data/seed/storefront_specs/multilingual.json`, `scripts/evaluate_multilingual.py`, `services/nlp-service/tests`

**Functions/modules:** `_shop_name()`, `_heuristic_fallback_extractor()`, `extract_storefront_spec()`, `measure_text()`

**Dependencies:** AAY-03; AAY-04

**Expected deliverables:** Updated fallback extraction if required; Per-locale evaluation table; NLP regression tests

**Testing requirements:** python -m pytest tests -q from services/nlp-service; Offline multilingual evaluator run

**Acceptance criteria:** Gold-set thresholds still pass; Confirmed multilingual parsing defects are fixed; Results distinguish fallback from live mode

**Integration/handoff:** Feeds Dhiren's localized draft editing and layout. AAY-08 measures final NLP behavior.

#### Dhiren — DHI-06 — Draft editing, localization and invalid-field UX

- **Date and weekday:** Wednesday, 30 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07 Flutter
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Ensure users can correct extraction errors and understand locale-sensitive generated pages. Inspect DraftScreen and copy/localization tables; verify required fields, blank shop-name handling, product editing, locale selection and validation messages for English/Hindi/Marathi.

**Implementation steps:**
1. Test editing of name, category, products, contact, hours and location.
2. Verify invalid_fields are mapped to user-facing issues.
3. Check all three locale strings and layout locale handoff.
4. Fix defects and add widget/unit tests if supported.

**Files/modules involved:** `voicefront/lib/screens/draft_screen.dart`, `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/services/copy.dart`, `voicefront/lib/services/account_manager.dart`

**Functions/modules:** `DraftScreen`, `VoiceFrontCopy`, `_edit()`, `StorefrontVersion`

**Dependencies:** AAY-03; AAY-06; DHI-02

**Expected deliverables:** Draft/localization validation; UX fixes; Widget or unit tests

**Testing requirements:** flutter test when available; flutter analyze when available

**Acceptance criteria:** Users can repair incomplete specs; Locale labels and generated Accept-Language agree; No user input is silently dropped

**Integration/handoff:** Uses NLP invalid_fields and feeds layout locale. DHI-07 verifies QA and version lifecycle UX.

#### Sarvesh — SAR-06 — Repair-learning scope decision and S3/CloudFront safety verification

- **Date and weekday:** Wednesday, 30 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05/M06
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Close the FAISS/CodeBERT decision and verify publish prefix/invalidation behavior without live AWS. Document SQLite reuse as the implemented learning mechanism; verify safe version IDs, storefront prefix isolation, upload/invalidation/poll ordering and failure handling using tests and stubs.

**Implementation steps:**
1. Review prefix and version validation tests.
2. Verify invalidation poll timeout and error handling.
3. Document that FAISS/CodeBERT is deferred unless scope changes.
4. Run publish tests.

**Files/modules involved:** `services/publish-service/core/s3_uploader.py`, `services/publish-service/tests`, `docs/DECISIONS.md`, `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`

**Functions/modules:** `_storefront_key()`, `upload_bundle()`, `verify_prefix_isolation()`, `invalidate_cloudfront()`, `wait_for_invalidation()`, `publish_storefront()`

**Dependencies:** SAR-05

**Expected deliverables:** Learning-scope decision; S3/CloudFront verification note; Publish safety tests

**Testing requirements:** python -m pytest tests -q from services/publish-service; Relevant root security/e2e tests

**Acceptance criteria:** Only storefront prefix is public; Traversal version IDs are rejected; Polling failure does not report a false live success

**Integration/handoff:** Feeds publication acceptance criteria and SID-11. SAR-07 executes live/stubbed publish evidence.

### Thursday, 31 December 2026 — Phase 2 - Feature Completion and Integration Increment 1

**Daily note:** Second integration checkpoint; collect evidence before calendar-boundary dates.

#### Siddhesh — SID-07 — Failure propagation and CI integration gate

- **Date and weekday:** Thursday, 31 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M09 Integration
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Prove that dependency failures propagate honestly and CI executes the approved checks. Exercise ASR, NLP, layout, QA and publish failure paths with unavailable upstreams; review CI workflow; fix only verified integration gaps and record evidence.

**Implementation steps:**
1. Review CI jobs for Python, integration, Docker and Flutter coverage.
2. Test unavailable QA and invalid version behavior.
3. Confirm skipped browser/Lighthouse tests are opt-in and explicit.
4. Record pipeline evidence and failures.

**Files/modules involved:** `.github/workflows/ci.yml`, `tests/e2e/test_versioned_publish.py`, `tests/security`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `VoiceFrontBackendService error handling`, `publish QA gate`, `verify_step.py`

**Dependencies:** SID-04; SID-05

**Expected deliverables:** Failure-propagation evidence; CI review note; Updated integration status

**Testing requirements:** python -m pytest tests/security -q; python -m pytest tests/e2e/test_versioned_publish.py -q; Workflow YAML inspection

**Acceptance criteria:** Publish blocks on unavailable/failed QA; Client exposes non-200 errors; CI commands and paths match the repository; Every failed gate is logged

**Integration/handoff:** M2 integration gate for all tracks. Sarvesh uses evidence for SAR-07; Dhiren uses failure semantics in APP-10.

#### Aayush — AAY-07 — Audio/text benchmark harness and honest measurement

- **Date and weekday:** Thursday, 31 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M02/M03 Evaluation
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Run the available evaluation harnesses and record measured voice/extraction results without inventing WER. Execute fallback/gold and multilingual text evaluation; inspect the audio manifest workflow; if licensed clips and Groq access are absent, record a blocker and run only deterministic checks.

**Implementation steps:**
1. Run gold-set and multilingual text evaluations.
2. Check audio manifest and WER test prerequisites.
3. Record sample counts, modes and failures.
4. Send measured values to Siddhesh for release evidence.

**Files/modules involved:** `scripts/evaluate_multilingual.py`, `services/asr-service/tests/integration/test_wer.py`, `services/nlp-service/tests/integration/test_schema_f1.py`, `docs/results.md`

**Functions/modules:** `measure_text()`, `measure_audio()`, `test_wer workflow`

**Dependencies:** AAY-05; AAY-06

**Expected deliverables:** Evaluation output; WER blocker or measured result; Latency and quality observations

**Testing requirements:** NLP gold-set pytest; Multilingual evaluator offline run; ASR integration test when clips and key exist

**Acceptance criteria:** Every reported value names mode, input set and environment; Missing audio data is logged, not replaced with a target; No synthetic transcript is presented as WER evidence

**Integration/handoff:** Feeds M2 measurement checkpoint and final docs. SID-11 uses the output for release candidate metrics.

#### Dhiren — DHI-07 — QA report, repair, preview and local-workspace lifecycle

- **Date and weekday:** Thursday, 31 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07 Flutter
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify that users can audit, repair, preview and publish only a passed version and that local history survives restarts. Inspect QA report display, repaired revision insertion, publish gating, preview URL scheme and DraftStore atomic writes; fix version/report inconsistencies and test corrupted workspace handling.

**Implementation steps:**
1. Trace passed/failed/repaired QA semantics.
2. Verify publish is disabled unless passed.
3. Verify preview scheme guard.
4. Test save/reload and corrupt JSON handling; fix defects.

**Files/modules involved:** `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/screens/webview_screen.dart`, `voicefront/lib/services/account_manager.dart`, `voicefront/lib/widgets/storefront_result_card.dart`

**Functions/modules:** `_audit()`, `_publish()`, `_preview()`, `DraftStore.load()`, `DraftStore.save()`, `StorefrontVersion.passed`

**Dependencies:** SID-04; SAR-04; DHI-02

**Expected deliverables:** Verified QA/version client flow; Persistence fixes; Tests or manual evidence

**Testing requirements:** flutter test when available; flutter analyze when available; Manual/static lifecycle walkthrough

**Acceptance criteria:** Repaired revision receives its own version ID and report; Publish cannot run for failed/unreviewed versions; Local save errors are surfaced and do not crash

**Integration/handoff:** Critical for M2 publish gate and M3 browser flow. SAR-07 confirms backend side of the same flow.

#### Sarvesh — SAR-07 — Browser QA report and controlled publish smoke evidence

- **Date and weekday:** Thursday, 31 December 2026
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M05/M06/M09
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Produce a reproducible browser QA result and either run a human-approved AWS smoke test or document why stub-only evidence is used. Run browser matrix and publish/repair E2E using the approved browser channel; if human-provided AWS credentials and bucket are available, execute one controlled publish and verify URL/bytes; otherwise run stub AWS and log blocker.

**Implementation steps:**
1. Run real-browser matrix.
2. Run versioned publish/repair E2E.
3. If approved, run live smoke and compare uploaded bytes.
4. Record exact results and remaining blockers.

**Files/modules involved:** `tests/e2e/test_versioned_publish.py`, `services/qa-service/core/detect_engine.py`, `services/publish-service/core/s3_uploader.py`, `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`

**Functions/modules:** `detect_violations()`, `publish_storefront()`, `browser matrix test`

**Dependencies:** SAR-02; SAR-04; SAR-06; DHI-04

**Expected deliverables:** Browser QA report; Publish smoke evidence or AWS blocker; Updated progress/blocker logs

**Testing requirements:** RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q

**Acceptance criteria:** Browser results identify browser/runtime and mode; No unverified live AWS claim; Any offline timeout failure is documented

**Integration/handoff:** M2/M3 QA and publish checkpoint. SID-10 uses evidence for hardening; SAR-11 uses it for staging decision.

### Friday, 1 January 2027 — Phase 2 - Feature Completion and Integration Increment 1

**Daily note:** Harden security, infrastructure and documentation before the calendar boundary.

#### Siddhesh — SID-08 — API-key workflow verification and documentation reconciliation

- **Date and weekday:** Friday, 1 January 2027
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M08/M11 Security/Docs
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify operator-key behavior end to end and reconcile stale project documentation. Trace Flutter operator-key prompt through publish; verify local HTTP host guard and invalid-key handling; update stale status claims in the plan docs and identify repository docs needing correction.

**Implementation steps:**
1. Trace 401 handling and key reuse in Flutter.
2. Verify HTTPS or localhost guard for sending a key.
3. List stale documentation claims and mark corrections.
4. Update plan docs and log remaining repository-doc work.

**Files/modules involved:** `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/services/voicefront_backend_service.dart`, `services/publish-service/routers/publish.py`, `docs/v2/IMPLEMENTATION_COMPLETE.md`, `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`

**Functions/modules:** `_publish()`, `_askForKey()`, `VoiceFrontBackendService.publish()`, `require_api_key()`

**Dependencies:** SID-05

**Expected deliverables:** Operator-key verification note; Documentation discrepancy list; Plan architecture update

**Testing requirements:** Flutter static inspection; python -m pytest services/publish-service/tests -q

**Acceptance criteria:** 401 prompts for a key once and retries safely; Keys are not persisted or logged; Documentation states actual limitations

**Integration/handoff:** Clarifies publication ownership and operator workflow. DHI-08 and SAR-11 use the verified workflow.

#### Aayush — AAY-08 — ASR error scenarios and NLP live/fallback measurement

- **Date and weekday:** Friday, 1 January 2027
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M02/M03 Verification
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Confirm error handling and compare live versus fallback behavior when credentials are available. Exercise empty/corrupt audio, oversized payload, unsupported media, upstream timeout and simulator mode; compare extraction modes and record differences, falling back to deterministic verification when live is unavailable.

**Implementation steps:**
1. Run negative ASR cases.
2. Verify HTTP codes and error codes.
3. Run NLP tests in available mode.
4. Update blocker log for unavailable live measurements.

**Files/modules involved:** `services/asr-service/tests`, `services/nlp-service/tests`, `docs/results.md`, `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`

**Functions/modules:** `validate_audio_content()`, `transcribe_audio()`, `extract_storefront_spec()`

**Dependencies:** AAY-05; AAY-06

**Expected deliverables:** Error-scenario results; Live/fallback comparison note; Updated results section

**Testing requirements:** ASR service pytest; NLP service pytest; Focused endpoint requests with invalid payloads

**Acceptance criteria:** Failures return honest error codes; No stack trace or secret is exposed; Mode is identified in measurements

**Integration/handoff:** Supplies failure-path evidence for SID-07 and SID-10. AAY-09 validates voice integration in the client.

#### Dhiren — DHI-08 — Client configuration, errors and maps-scope decision

- **Date and weekday:** Friday, 1 January 2027
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07/M04
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify API host/scheme configuration and client error handling, and close the Google Maps scope decision. Inspect API_HOST/API_SCHEME defaults, Android cleartext settings, timeouts, BackendException handling and operator key flow; record whether text-only location is the accepted release behavior.

**Implementation steps:**
1. Verify emulator and desktop/localhost API host behavior.
2. Map status codes to actionable client messages.
3. Check operator-key guard.
4. Record maps decision and renderer implication.

**Files/modules involved:** `voicefront/lib/services/voicefront_backend_service.dart`, `voicefront/lib/screens/chat_screen.dart`, `voicefront/android/app/src/main/AndroidManifest.xml`, `services/layout-service/core/renderer.py`, `services/layout-service/templates`

**Functions/modules:** `VoiceFrontBackendService._uri()`, `_decode()`, `_post()`, `BackendException`, `_renderLocation()`

**Dependencies:** SID-08; SID-05; DHI-02

**Expected deliverables:** Client configuration note; Error-handling improvements; Maps decision record

**Testing requirements:** flutter analyze when available; Static configuration inspection

**Acceptance criteria:** API scheme/host behavior is documented; Errors do not expose server internals; Maps is either explicitly deferred or scheduled as new work

**Integration/handoff:** Aligns client config with deployment constraints. SID-09 and SAR-11 use configuration guidance.

#### Sarvesh — SAR-08 — Compose build/runtime and container hardening checks

- **Date and weekday:** Friday, 1 January 2027
- **Project phase:** Phase 2 - Feature Completion and Integration Increment 1
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M10 Infrastructure
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify all five services are represented and containers meet the required runtime hardening. Inspect Compose services, volumes, health checks, env wiring and Dockerfiles; run config validation and build/runtime smoke if Docker is available; record non-root and volume permission issues.

**Implementation steps:**
1. Run docker compose config.
2. Check each service port, env, volume and health check.
3. Inspect Dockerfile user/workdir/dependencies.
4. Run build or start if daemon is available; otherwise log blocker.

**Files/modules involved:** `infra/docker/docker-compose.dev.yml`, `services/asr-service/Dockerfile`, `services/nlp-service/Dockerfile`, `services/layout-service/Dockerfile`, `services/qa-service/Dockerfile`, `services/publish-service/Dockerfile`

**Functions/modules:** `Docker Compose service graph`, `Health checks`, `Shared volume mounts`

**Dependencies:** SID-04; SID-06

**Expected deliverables:** Compose/container verification report; Runtime blockers

**Testing requirements:** docker compose -f infra/docker/docker-compose.dev.yml config; docker compose build when available; Service health checks when runnable

**Acceptance criteria:** Five services and ports match invariants; Shared bundle volumes align with env paths; Non-root runtime is verified; Docker unavailability is recorded honestly

**Integration/handoff:** Supplies infrastructure evidence to SID-11. SAR-09 validates Terraform and deployment configuration.

### Saturday, 2 January 2027 — Phase 3 - Hardening and Integration Increment 2

**Daily note:** No holiday was confirmed; keep coordination light and prioritize verification.

#### Siddhesh — SID-09 — Voice integration coordination and API documentation

- **Date and weekday:** Saturday, 2 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M09/M11 Integration/Docs
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Coordinate the Android voice pipeline integration and publish the current API/environment documentation. Run the Flutter-to-ASR-to-NLP path as far as the environment allows; verify request fields and typed errors; update API and environment notes without copying secrets.

**Implementation steps:**
1. Verify multipart filename, MIME type, language and timeout handling.
2. Verify transcript-to-extract request payload.
3. Run available tests and record device/tool limitations honestly.
4. Update API and environment documentation.

**Files/modules involved:** `voicefront/lib/services/voicefront_backend_service.dart`, `services/asr-service/routers/transcribe.py`, `services/nlp-service/routers/extract.py`, `docs/procedure/environment.md`, `VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md`

**Functions/modules:** `VoiceFrontBackendService.transcribe()`, `extractStorefront()`, `transcribe_audio_endpoint()`, `extract_nlp_metadata()`

**Dependencies:** AAY-02; AAY-05; DHI-05

**Expected deliverables:** Voice integration verification note; Updated API/environment documentation; Blocker entries for unavailable device/tooling

**Testing requirements:** python -m pytest services/asr-service/tests -q; python -m pytest services/nlp-service/tests -q; Flutter test/analyze when toolchain is available

**Acceptance criteria:** Client request shape matches ASR and NLP contracts; Failure response behavior is documented; No secrets are written to docs

**Integration/handoff:** M3 voice integration checkpoint. Aayush and Dhiren resolve defects in AAY-10 and DHI-10.

#### Aayush — AAY-09 — Voice pipeline integration support and transcript-to-spec verification

- **Date and weekday:** Saturday, 2 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M09 Integration
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Verify the ASR-to-NLP handoff used by the Flutter voice flow and resolve backend-side defects. Coordinate with Siddhesh and Dhiren; validate transcript request/response and extraction payload; use a recorded sample when available and exercise failure responses without editing Flutter-owned files.

**Implementation steps:**
1. Validate multipart field names and locale values.
2. Confirm transcript text can be submitted as prompt.
3. Test live failure and fallback behavior.
4. Report client-side issues to Dhiren using a blocker entry.

**Files/modules involved:** `services/asr-service/routers/transcribe.py`, `services/asr-service/core/whisper_engine.py`, `services/nlp-service/routers/extract.py`, `services/nlp-service/core/schema_builder.py`

**Functions/modules:** `transcribe_audio_endpoint()`, `extract_nlp_metadata()`, `VoiceFrontBackendService.transcribe() contract`

**Dependencies:** AAY-02; AAY-05

**Expected deliverables:** Voice handoff verification note; Backend fixes or explicit blockers

**Testing requirements:** ASR and NLP service pytest suites; Endpoint handoff smoke test with fixture bytes

**Acceptance criteria:** Payloads match the client contract; Backend errors are actionable; Cross-owner issues are handed off, not silently edited

**Integration/handoff:** M3 voice checkpoint with Dhiren and Siddhesh. AAY-10 measures final latency and fallback path.

#### Dhiren — DHI-09 — Client accessibility and usability check

- **Date and weekday:** Saturday, 2 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07 Flutter
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Check keyboard focus, labels, contrast, touch targets, localization and error messages in the Flutter client. Inspect widget semantics and source styles; run available Flutter accessibility checks; record concrete issues and fix high-impact items in client-owned files.

**Implementation steps:**
1. Inspect semantics, labels and focus order.
2. Check touch target sizes and text scaling.
3. Verify error/empty states in all locales.
4. Fix issues or log blockers.

**Files/modules involved:** `voicefront/lib/main.dart`, `voicefront/lib/screens/chat_screen.dart`, `voicefront/lib/screens/draft_screen.dart`, `voicefront/lib/screens/webview_screen.dart`, `voicefront/lib/theme/app_theme.dart`

**Functions/modules:** `MaterialApp`, `ChatScreen`, `DraftScreen`, `StorefrontPreviewScreen`, `ThemeData`

**Dependencies:** DHI-06; DHI-07

**Expected deliverables:** Accessibility checklist; Client fixes; Residual limitations

**Testing requirements:** flutter test when available; flutter analyze when available; Manual device/browser review when available

**Acceptance criteria:** Primary controls have labels; Errors are visible without relying on color; Supported locales remain readable

**Integration/handoff:** Supports release quality and user-facing acceptance. DHI-11 includes defects in release-candidate fixes.

#### Sarvesh — SAR-09 — Terraform plan and deployment configuration decision

- **Date and weekday:** Saturday, 2 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M10 Infrastructure
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Validate private S3/CloudFront infrastructure and record the configuration needed for staging. Inspect Terraform for private bucket, OAC, CloudFront, allowed methods and outputs; run fmt/validate/plan only if Terraform and variables are available; never run apply; record required domain/bucket/distribution env values.

**Implementation steps:**
1. Inspect resources against D-05 and publish URL scheme.
2. Run terraform fmt -check and validate/plan if installed.
3. Create env-variable checklist from outputs.
4. Record human approval requirement for apply.

**Files/modules involved:** `infra/terraform/s3_cloudfront.tf`, `infra/terraform/variables.tf`, `infra/terraform/main.tf`, `infra/terraform/README.md`, `infra/terraform/terraform.tfvars.example`

**Functions/modules:** `Terraform plan`, `CloudFront OAC`, `S3 bucket policy`

**Dependencies:** SAR-06; SAR-08

**Expected deliverables:** Terraform validation/plan evidence or blocker; Deployment configuration checklist

**Testing requirements:** terraform fmt -check -recursive; terraform validate when initialized; terraform plan without apply

**Acceptance criteria:** No apply is executed by an agent; Private S3/OAC is confirmed; Required human inputs are listed; Plan/validate limitations are recorded

**Integration/handoff:** Feeds deployment runbook and staging decision. SAR-11 uses checklist in staging/runbook work.

### Monday, 4 January 2027 — Phase 3 - Hardening and Integration Increment 2

**Daily note:** Saturday focused on browser E2E, security regression and latency.

#### Siddhesh — SID-10 — Browser E2E coordination and security regression

- **Date and weekday:** Monday, 4 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M09 Integration/Security
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Drive the integrated browser pipeline and security regression to a measurable result. Run browser E2E with the documented Chrome channel, inspect QA/publish interaction, execute security tests and log any environmental or product failures with evidence.

**Implementation steps:**
1. Run security regression suite.
2. Run browser E2E with QA_CHROMIUM_CHANNEL=chrome or the agreed browser.
3. Separate product failures from missing-network failures.
4. Record results and assign blockers.

**Files/modules involved:** `tests/e2e/test_versioned_publish.py`, `tests/security`, `services/qa-service/core/detect_engine.py`, `services/publish-service/routers/publish.py`, `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`

**Functions/modules:** `detect_violations()`, `_server_side_qa_passed_check()`, `publish()`, `Snapshot tests`

**Dependencies:** SAR-02; SAR-04; SAR-07; DHI-07

**Expected deliverables:** Browser E2E evidence; Security regression result; Updated blocker log

**Testing requirements:** python -m pytest tests/security -q; RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q

**Acceptance criteria:** Commands and outcomes are recorded; No external network failure is misreported as a product pass; Security regressions pass or have blocker IDs

**Integration/handoff:** M3/M4 hardening evidence. Unresolved items enter SID-11 and SAR-11 carry-forward.

#### Aayush — AAY-10 — Voice/NLP latency and fallback path measurement

- **Date and weekday:** Monday, 4 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M09 Performance
- **Priority / effort / status:** P1 / 6h / NOT STARTED

**Detailed implementation instructions:** Measure service latency for deterministic paths and document live-path prerequisites. Time NLP fallback extraction, normalization and endpoint overhead; inspect timeout values for ASR and NLP; record results and any paths that cannot be measured without live credentials.

**Implementation steps:**
1. Run repeated offline extraction timings.
2. Record median and range with environment notes.
3. Review ASR/NLP timeouts against client timeouts.
4. Record live blockers and remaining measurement needs.

**Files/modules involved:** `services/asr-service/core/whisper_engine.py`, `services/nlp-service/core/schema_builder.py`, `docs/results.md`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `extract_storefront_spec()`, `transcribe_audio()`, `EXTRACTION_TIMEOUT_SECONDS`

**Dependencies:** AAY-08; AAY-09

**Expected deliverables:** Timing table; Timeout consistency check; Updated progress evidence

**Testing requirements:** Small deterministic timing script using existing public functions; Existing NLP tests

**Acceptance criteria:** Measurements are reproducible and include mode; Timeout mismatch is reported or fixed; No single-run time is presented as a guarantee

**Integration/handoff:** Feeds SID-11 and the under-five-minute end-to-end assessment. SID-10 includes timing evidence in release checks.

#### Dhiren — DHI-10 — Final platform-scope decision and Flutter regression

- **Date and weekday:** Monday, 4 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M07 Release Hardening
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Close the supported-platform scope and verify the client build/test state. Run available Flutter analyze/test/build checks; document Android as verified or blocked; do not claim iOS/Windows/Web recording; implement small regressions found in integration.

**Implementation steps:**
1. Run Flutter analyze and test if toolchain is available.
2. Check supported platform documentation against code.
3. Fix integration regressions.
4. Record blockers for unavailable build tools.

**Files/modules involved:** `voicefront/pubspec.yaml`, `voicefront/test/widget_test.dart`, `voicefront/lib`, `voicefront/android`

**Functions/modules:** `Flutter test/analyze`, `Android recording channel`, `Chat/backend service`

**Dependencies:** DHI-05; DHI-07; SID-10

**Expected deliverables:** Platform support statement; Flutter regression result; Fixes or blocker log

**Testing requirements:** flutter analyze; flutter test; Android build or device run when available

**Acceptance criteria:** Supported platform claim matches code and evidence; Any Flutter defects are fixed or carried; No silent failure on unsupported platforms

**Integration/handoff:** M3/M4 client hardening. DHI-11 finishes carried defects.

#### Sarvesh — SAR-10 — Integrated browser/failure-path verification and final QA report

- **Date and weekday:** Monday, 4 January 2027
- **Project phase:** Phase 3 - Hardening and Integration Increment 2
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M09/M05
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Re-run browser and failure checks after fixes and produce the final QA evidence package. Execute targeted browser matrix, QA/publish E2E and failure cases; verify no regression in repair, SQLite reuse, publish blocking or error responses; classify every failure by environment or product.

**Implementation steps:**
1. Run QA/publish unit and integration suites.
2. Run browser matrix and E2E with approved environment.
3. Repeat failed cases once and capture logs.
4. Record final QA report and blocker classification.

**Files/modules involved:** `tests/e2e/test_versioned_publish.py`, `services/qa-service/tests`, `services/publish-service/tests`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `detect_violations()`, `repair_document()`, `publish()`, `Browser pipeline tests`

**Dependencies:** SID-07; SID-09; SAR-07; DHI-07

**Expected deliverables:** Final QA evidence package; Updated blocker classifications

**Testing requirements:** QA service pytest; Publish service pytest; Browser E2E and matrix tests

**Acceptance criteria:** Pass/fail counts match commands; Environment failures are distinct from product failures; No critical violation is ignored by the no-critical gate

**Integration/handoff:** M3 hardening gate with Siddhesh. SAR-11 resolves carried QA/publish defects.

### Tuesday, 5 January 2027 — Phase 4 - Release Candidate and Staging

**Daily note:** Resolve carried defects and prepare the release candidate.

#### Siddhesh — SID-11 — Release-candidate metrics and rehearsal preparation

- **Date and weekday:** Tuesday, 5 January 2027
- **Project phase:** Phase 4 - Release Candidate and Staging
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M11 Release
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Assemble honest release-candidate evidence and prepare the final rehearsal. Collect measured test, browser, latency, publication and quality results from all tracks; reconcile acceptance criteria; prepare a rehearsal checklist and unresolved-risk list.

**Implementation steps:**
1. Collect command outputs and commit/change references from each owner.
2. Mark tasks COMPLETED only when evidence proves acceptance criteria.
3. Carry forward incomplete work with preserved IDs.
4. Prepare rehearsal script and backup plan.

**Files/modules involved:** `docs/results.md`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`, `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`, `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md`

**Functions/modules:** `Release evidence aggregation`, `Acceptance-criteria review`

**Dependencies:** All D1-D10 tasks

**Expected deliverables:** Release-candidate status report; Rehearsal checklist; Carry-forward list

**Testing requirements:** Review all proof command results; Confirm full standard suite status

**Acceptance criteria:** Every status has evidence; Unfinished work remains visible; No target is presented as a measured result

**Integration/handoff:** M4 release-candidate gate. All owners address carry-forward work before SID-12.

#### Aayush — AAY-11 — Resolve carried ASR/NLP defects and update service notes

- **Date and weekday:** Tuesday, 5 January 2027
- **Project phase:** Phase 4 - Release Candidate and Staging
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M02/M03 Release Candidate
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Close carried voice/extraction defects and provide accurate module notes for release. Address only prioritized defects from AAY-08 to AAY-10; rerun ASR/NLP tests and multilingual/gold evaluations; summarize supported languages, fallback rules and limitations.

**Implementation steps:**
1. Review carry-forward list.
2. Fix prioritized defects with focused tests.
3. Rerun all ASR/NLP checks.
4. Update documentation and report evidence.

**Files/modules involved:** `services/asr-service`, `services/nlp-service`, `docs/results.md`, `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`

**Functions/modules:** `ASR request flow`, `NLP extraction and validation flow`

**Dependencies:** AAY-08; AAY-09; AAY-10

**Expected deliverables:** Resolved defects; Final ASR/NLP evidence; Updated limitations

**Testing requirements:** python -m pytest tests -q from services/asr-service; python -m pytest tests -q from services/nlp-service

**Acceptance criteria:** No known P0 defect remains without a blocker; All service tests pass; Documentation matches measured behavior

**Integration/handoff:** Release-candidate input for SID-11 and SAR-11. AAY-12 performs final regression and rehearsal support.

#### Dhiren — DHI-11 — Resolve carried layout/client defects for release candidate

- **Date and weekday:** Tuesday, 5 January 2027
- **Project phase:** Phase 4 - Release Candidate and Staging
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M04/M07 Release Candidate
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Close prioritized carry-forward defects in layout and Flutter before final rehearsal. Review blockers from DHI-05 through DHI-10; fix high-priority client or layout issues; rerun layout and Flutter checks; prepare accurate module notes.

**Implementation steps:**
1. Select carried defects by release impact.
2. Implement minimal fixes with tests.
3. Rerun layout tests and Flutter checks.
4. Report evidence and remaining blockers.

**Files/modules involved:** `services/layout-service`, `voicefront/lib`, `voicefront/test`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `Layout render pipeline`, `Flutter chat-to-publish flow`

**Dependencies:** DHI-08; DHI-09; DHI-10

**Expected deliverables:** Resolved layout/client defects; Release-candidate evidence; Module notes

**Testing requirements:** python -m pytest tests -q from services/layout-service; flutter analyze/test when available

**Acceptance criteria:** No known P0 layout/client defect remains without a blocker; Safe escaping and version behavior are preserved

**Integration/handoff:** Release-candidate input for SID-11 and SAR-11. DHI-12 performs final client/layout rehearsal.

#### Sarvesh — SAR-11 — Deployment runbook, staging decision and carried QA/publish fixes

- **Date and weekday:** Tuesday, 5 January 2027
- **Project phase:** Phase 4 - Release Candidate and Staging
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M10/M11 Release Candidate
- **Priority / effort / status:** P0 / 7h / NOT STARTED

**Detailed implementation instructions:** Prepare the release runbook, close prioritized QA/publish issues and document staging readiness. Write/update operational runbook, fix prioritized carry-forward defects in QA/publish/infra, rerun related tests and produce an environment/credential checklist for human-approved staging.

**Implementation steps:**
1. Review carried defects and choose release blockers.
2. Fix and test prioritized QA/publish/infra issues.
3. Write startup, health, build, deploy, rollback and credential checklist.
4. Record staging result or blocker.

**Files/modules involved:** `infra/terraform/README.md`, `infra/docker/docker-compose.dev.yml`, `services/qa-service`, `services/publish-service`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `Release candidate QA`, `Staging checklist`, `Rollback steps`

**Dependencies:** SAR-08; SAR-09; SAR-10

**Expected deliverables:** Deployment/rollback runbook; QA/publish release-candidate fixes; Staging readiness statement

**Testing requirements:** QA service pytest; Publish service pytest; Compose config validation; Terraform validation if available

**Acceptance criteria:** Runbook uses actual ports, env variables and paths; No secret values are included; Release blockers are explicit

**Integration/handoff:** Release-candidate input for SID-11 and SID-12. SAR-12 performs final QA and release sign-off support.

### Wednesday, 6 January 2027 — Phase 5 - Final Verification and Handover

**Daily note:** Final regression, rehearsal, documentation and sign-off.

#### Siddhesh — SID-12 — Final regression, rehearsal sign-off and handover report

- **Date and weekday:** Wednesday, 6 January 2027
- **Project phase:** Phase 5 - Final Verification and Handover
- **Assigned track:** Architecture, Contracts, Security, Integration and Release Lead
- **Module:** M11 Release
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Close the plan with a final integrated regression, rehearsal and explicit release decision. Run the agreed regression commands, document rehearsal outcomes, verify plan/file consistency and record blockers that remain external to the team.

**Implementation steps:**
1. Run final Python suites and available Flutter/browser checks.
2. Compare results with acceptance criteria.
3. Record PASS, PARTIAL or BLOCKED per criterion.
4. Publish handover summary and remaining work.

**Files/modules involved:** `VoiceFront_Development_Plan/MASTER_DAY_BY_DAY_PLAN.md`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`, `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`, `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md`

**Functions/modules:** `Final integration report`, `Carry-forward closure`

**Dependencies:** SID-11; AAY-11; DHI-11; SAR-11

**Expected deliverables:** Final sign-off report; Final blocker list; Updated progress tracker

**Testing requirements:** Root and service pytest suites; Opt-in browser suite when environment permits; Flutter checks when toolchain permits

**Acceptance criteria:** Results are measured and linked to commands; Skipped tests are explicit; Remaining blockers have next actions; No task is silently removed

**Integration/handoff:** M5 final release gate. Handover to project team and guide.

#### Aayush — AAY-12 — Final ASR/NLP regression and voice rehearsal support

- **Date and weekday:** Wednesday, 6 January 2027
- **Project phase:** Phase 5 - Final Verification and Handover
- **Assigned track:** Voice Input, ASR and NLP/Multilingual Extraction Engineer
- **Module:** M11 Release
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Provide final voice/extraction evidence and support the integrated rehearsal. Run ASR/NLP suites and available evaluations, verify no test is skipped without reason, participate in the voice rehearsal and report exact results to Siddhesh.

**Implementation steps:**
1. Run final ASR/NLP suites.
2. Run available evaluations and record mode/sample size.
3. Support live rehearsal and fallback path.
4. Update tracker and report blockers.

**Files/modules involved:** `services/asr-service/tests`, `services/nlp-service/tests`, `docs/results.md`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `Final ASR/NLP regression`, `Rehearsal voice path`

**Dependencies:** AAY-11; SID-11; DHI-11

**Expected deliverables:** Final voice/extraction evidence; Rehearsal notes

**Testing requirements:** ASR service pytest; NLP service pytest; Available multilingual/gold evaluation

**Acceptance criteria:** Results are measured and recorded; Skipped or unavailable checks are explicit; No unverified live claim is made

**Integration/handoff:** M5 final release evidence. Siddhesh records the final sign-off decision.

#### Dhiren — DHI-12 — Final layout/Flutter regression and rehearsal support

- **Date and weekday:** Wednesday, 6 January 2027
- **Project phase:** Phase 5 - Final Verification and Handover
- **Assigned track:** Layout Rendering and Flutter Client Engineer
- **Module:** M11 Release
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Provide final client/layout evidence and run the demo client path during rehearsal. Run layout suites, available Flutter checks and a final render matrix; execute the client rehearsal flow and hand exact results to Siddhesh.

**Implementation steps:**
1. Run layout tests and render matrix.
2. Run Flutter analyze/test/build if available.
3. Perform rehearsal path with current backend.
4. Record outcomes and remaining blockers.

**Files/modules involved:** `services/layout-service/tests`, `voicefront/lib`, `voicefront/test`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `Final layout regression`, `Client rehearsal`

**Dependencies:** DHI-11; SID-11; AAY-11; SAR-11

**Expected deliverables:** Final layout/client evidence; Rehearsal notes

**Testing requirements:** Layout service pytest; Layout/root rendering tests; Flutter checks when available

**Acceptance criteria:** Results are measured; Unavailable checks are explicit; Demo client path works or blocker is documented

**Integration/handoff:** M5 final release evidence. Siddhesh records the final sign-off decision.

#### Sarvesh — SAR-12 — Final QA/publish regression and release readiness confirmation

- **Date and weekday:** Wednesday, 6 January 2027
- **Project phase:** Phase 5 - Final Verification and Handover
- **Assigned track:** QA, Repair, Publishing and Infrastructure Engineer
- **Module:** M11 Release
- **Priority / effort / status:** P0 / 6h / NOT STARTED

**Detailed implementation instructions:** Confirm final QA, repair, publish gate and infrastructure readiness for handover. Run final QA/publish suites and available browser/infra checks; confirm publish gate and repair behavior remain intact; report measured outcomes and unresolved blockers to Siddhesh.

**Implementation steps:**
1. Run QA and publish suites.
2. Run available browser E2E and Compose config check.
3. Verify repair and publication blockers unchanged.
4. Record final evidence and blockers.

**Files/modules involved:** `services/qa-service/tests`, `services/publish-service/tests`, `infra/docker/docker-compose.dev.yml`, `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`

**Functions/modules:** `Final QA/publish regression`, `Release readiness check`

**Dependencies:** SAR-11; SID-11; DHI-11; AAY-11

**Expected deliverables:** Final QA/publish evidence; Release readiness note

**Testing requirements:** QA service pytest; Publish service pytest; Browser E2E when environment permits; Compose config validation

**Acceptance criteria:** All runnable checks have recorded outcomes; No failed bundle can publish; Unavailable live checks are explicit blockers

**Integration/handoff:** M5 final release evidence. Siddhesh records the final sign-off decision.

## Integration Checkpoints

- **IC-0 — 24 Dec 2026, end of day:** baseline commands/results, dirty-tree classification and blocker list recorded.
- **IC-1 — 28 Dec 2026, end of day:** contracts, shared schema, health endpoints, version lifecycle and per-service tests align.
- **IC-2 — 31 Dec 2026, end of day:** offline/text pipeline, voice handoff, QA repair/publish gate and failure propagation demonstrated with evidence.
- **IC-3 — 2 Jan 2027, end of day:** browser/CI/security/config checks and API/environment docs reconciled.
- **IC-4 — 5 Jan 2027, end of day:** release-candidate regression, metrics, runbook and staging decision complete.
- **IC-5 — 6 Jan 2027, end of day:** final rehearsal and acceptance decisions signed off; unresolved items remain in blocker/carry-forward log.

## QA Checkpoints

- **Q-0 — 23 Dec:** baseline root/service suites and schema drift.
- **Q-1 — 26 Dec:** service suites after contract/rendering/QA changes; browser dependency and fixture behavior.
- **Q-2 — 30 Dec:** repair re-audit, byte-identical publish, browser matrix, text/voice handoff and failure cases.
- **Q-3 — 2 Jan:** full browser E2E, security regression, ASR/NLP measurement and client/layout regression.
- **Q-4 — 4 Jan:** release-candidate suites after carried fixes.
- **Q-5 — 5 Jan:** final regression and rehearsal; skipped checks must state exact reason.

## Testing Strategy

- Run Python suites from the repository root and from each service directory to avoid the shared `core` module collision.
- Run `python scripts/check_invariants.py --rule schema-drift` whenever schema-related files change.
- Run browser tests only with a documented browser channel, e.g. `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome`; record browser and axe-core versions/paths.
- Run Flutter `analyze`, `test` and an Android build/device check when the toolchain is available; record toolchain absence as BLOCKED rather than PASS.
- Use stubbed AWS clients for repeatable integration tests; run live S3/CloudFront only as a human-approved smoke test.
- Record every test command, exit status, pass/fail/skip count and environmental limitation. Never convert a target into a measured result.
- QA treats no critical violations as pass. Repairs count only after a fresh re-audit and preservation of storefront facts.
- Every task must include at least the listed task-level tests and the relevant regression suite for touched modules.

## Release and Publishing Strategy

- Release candidate is accepted only when all P0 tasks are COMPLETED or explicitly BLOCKED with a documented external dependency.
- Layout must return a stored UUID version; QA must audit that exact version; publish must re-audit and upload only a passing stored version.
- Publish requires a configured domain, S3 bucket, CloudFront distribution, region and operator API key; incomplete configuration fails closed.
- Terraform `plan` may be run by the team; `apply` remains a human action after review.
- Final release rehearsal includes text demo, Android voice demo if available, offline fallback, browser QA, publish gate and backup assets.
- Release notes must separate implemented, partially implemented, deferred and environment-blocked items.

## Risk Management

- **Dirty working tree:** baseline results can be misattributed unless the intended change set is reviewed and committed by the team.
- **Browser environment:** managed Playwright Chromium may be missing; external images in fixtures may time out offline and cause QA 500 / publish 502.
- **Live credentials and quota:** Groq and AWS behavior cannot be proven without approved access; WER and real publication may remain blocked.
- **Scope drift:** the abstract describes Postgres, FAISS, IndicLID/IndicXlit, TF-IDF/kNN, Maps, Next.js and 50 rules that are not current implementation.
- **Flutter tooling and devices:** static analysis, tests and Android recording may be unavailable; unsupported platforms must not appear functional.
- **Auth boundary:** current API-key protection is not end-user authentication or multi-tenancy; publish misuse remains a high-impact risk if keys leak.
- **Calendar uncertainty:** holidays and availability were not supplied; any interruption must update dependencies, daily sheets and milestone dates.
- **Cross-owner file overlap:** shared schema/common utilities/integration tests require one merge owner and explicit handoff.

## Failure and Findings Reporting

- Every daily sheet and individual plan includes potential failures to check before work and an end-of-day failures/findings report.
- At end of day, report actual failures, new findings, decisions needed, evidence, impact, mitigation and affected tasks/owners.
- Record blockers in `TRACKING/BLOCKER_LOG.md` with ID, date, owner, severity, impact, next action and target date.
- Record plan/scope/status changes in `TRACKING/CHANGE_LOG.md`; never silently edit a task away.
- For unfinished work, preserve the original task ID, original status and completion evidence, state the reason and remaining work, recalculate dependencies and assign a revised target date.
- Update the master plan, the owner's individual plan and the next daily execution sheet whenever a task is carried forward.
- If a failure affects another track, notify the accountable owner and update dependent tasks/integration milestones in the same change.

## Completion Criteria

- All P0 tasks are COMPLETED with evidence or BLOCKED by a documented external dependency approved by Siddhesh.
- Root and five service Python suites pass, with any skipped tests explicitly justified.
- Schema drift check passes; fixed ports, routes, service split and schema SSOT remain unchanged.
- Browser QA/repair/publish-gate evidence is recorded for the environment used; live AWS is marked verified only after a real smoke test.
- Flutter text flow is verified; voice flow and platform support are accurately classified as verified, partial or blocked.
- No failed or unavailable QA result can reach S3 upload; no secret is committed.
- Measured results are recorded next to targets, and deferred abstract features are explicitly listed.
- Final handover includes directory inventory, progress/blocker/change logs, runbook and demo/fallback instructions.

## Final Verification and Handover (measured 2026-12-31)

**Final release decision: PARTIAL.** The plan's hard technical gates are measured and
green for the current offline/demo scope, but the release is not READY because
other-owner carry-forward tasks and live/external proofs remain incomplete.

### Final Measured Results

| Check | Result |
|---|---|
| Root suite | `210 passed, 5 skipped` (skips: opt-in browser tests, browser integration checkpoint, Lighthouse, Docker runtime `B-014`) |
| Service suites | ASR `26`, NLP `7`, layout `9`, QA `39`, publish `35` passed |
| Failure propagation | `8 passed` |
| Security | `84 passed, 1 skipped` (`B-014` Docker runtime) |
| Browser E2E | `2 passed` with system Chrome `159.0.8154.113` via `QA_CHROMIUM_CHANNEL=chrome` |
| Flutter | analyze clean; `17` tests passed |
| Schema drift / Compose config | `PASS schema drift`; Compose config exit 0 |

### Remaining Work and Next Actions

- Preserve unfinished IDs in `TRACKING/PROGRESS_TRACKER.md`: AAY-03 through AAY-12,
  DHI-06 through DHI-12, and SAR-09 through SAR-12.
- Keep `B-001`, `B-003`, `B-005`, `B-006`, `B-008`, `B-014`, and `B-015` visible in
  `TRACKING/BLOCKER_LOG.md` with their next actions.
- Run live audio/device rehearsal only with approved clips, keys, and an Android
  device/emulator; run live AWS publication only after human approval.
- Do not claim release READY until the acceptance criteria are fully met and the
  rehearsal/backup evidence is complete.

The detailed handover is in `TRACKING/SID-12_FINAL_HANDOVER_EVIDENCE.md`; measured
commands and the rehearsal/backup plan are in `docs/results.md`.
