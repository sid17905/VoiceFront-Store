# VoiceFront | Recovery and stabilization plan

[Plan index](README.md) · [Team assignments](MASTER_PHASE_PLAN.md)

**Prepared 1 January 2027, Asia/Kolkata** · [Status and defect register](VOICEFRONT_HANDOFF_2027-01-01.md) · [Component research and matching](VOICEFRONT_COMPONENT_MATCHING_2027-01-01.md)

**Goal** A merchant can speak or type a brief, correct facts, preview the right accessible storefront, publish exactly the reviewed revision and recover from failures. The release standard proposed here is zero known P0/P1 defects, attributable evidence and named limits. No finite test run establishes zero latent bugs.

## Execution rules

This is a planning document. STAB and CMP IDs are proposed work packages, not registered verifier steps. Before implementation map a package to an eligible [agent-contract step](../../AGENT_CONTRACT.md), its allowed files and `python scripts/verify_step.py <ID>` proof. If scope or proof is missing, obtain a registered step and owner decision first. Never infer green from an absent verifier entry. Retain I-P1–I-P5, I-T1–I-T5 and the [decision register](../../DECISIONS.md).

- Work through one eligible step group at a time. Owners may prepare reviews and inputs while waiting. Do not merge dependent changes ahead of accepted evidence.
- For each fix, reproduce, add a regression case, observe the incorrect behavior, correct the implementation, rerun affected and dependent checks, obtain independent review and save evidence. Add fixtures without rewriting historical ones.
- Record the exact command, exit, skip reason, mode, environment and proof output. If a proof fails twice for the same reason, stop and report. Respect emergency stops in the invariants.
- Preserve five services, fixed public routes, ports and response shapes, Pydantic authority, shared Groq access, HTTP boundaries and read-only runtime data. No new heavy dependencies without a decision.
- Separate documentation from code changes. Only use authorized D1–D7 scopes. No pushing, cloud mutation, Terraform apply, key rotation, editing `.env`, deleting fixtures or weakening assertions.
- Preserve task-level Astra validation and handoffs per [acceptance criteria](../../../VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md). Keep unavailable checks visible and record approval for exceptions.

## A. Finish the original plan first

At 5f3c566 only the DHI rows below remain open on main. Use the AAY rows for regression checks. Workstream numbers 0 to 7 correspond to phases 1 to 8 in the master plan. Based on the [dependency tracker](../../../VoiceFront_Development_Plan/INTEGRATION/DEPENDENCY_TRACKER.md) and [integration schedule](../../../VoiceFront_Development_Plan/INTEGRATION/INTEGRATION_SCHEDULE.md). The table preserves the original prerequisites. The exit column adds recommendations from the audit. P1 work on a P0 dependency path must finish first.

| Original ID | Priority / effort | Prerequisites | Work and required evidence |
|---|---|---|---|
| AAY-03 | P0 6h | SID-02, SID-03 | Check model corrections, association and omitted items using BUG-003. Confirm structured issues. |
| AAY-04 | P1 6h | AAY-03 | Add multilingual and edge fixtures for incorrect or extra catalog facts. Freeze expected outputs independently. |
| AAY-05 | P1 6h | AAY-02 | Verify language hints, detected language, digit normalization, explicit simulator and unavailable upstream. |
| AAY-06 | P0 6h | AAY-03, AAY-04 | Correct BUG-001, 002 and 004 in fallback. Repeat gold, development and holdout checks. |
| AAY-07 | P0 7h | AAY-05, AAY-06 | Record licensed audio availability, actual text evaluation and per-mode counts. Flag B-005 if live runs unavailable. |
| AAY-08 | P1 6h | AAY-05, AAY-06 | Verify unsupported, corrupt, empty, oversized and timed-out requests. Distinguish live from fallback. |
| AAY-09 | P0 6h | AAY-02, AAY-05 | Verify transcript → spec → editable draft. Recheck with final AAY-06 behavior and Android evidence. |
| AAY-10 | P1 6h | AAY-08, AAY-09 | Record latency distributions, retry behavior, timeouts and unavailable paths. |
| DHI-06 | P1 6h | AAY-03, AAY-06, DHI-02 | Reproduce BUG-005. Verify localized validation, required fields and nested edits. |
| DHI-07 | P0 6h | SID-04, SAR-04, DHI-02 | Verify repair revisions, fresh QA, preview, publication gating, save and reload. Repeat with DHI-06 integrated. |
| DHI-08 | P1 6h | SID-08, SID-05, DHI-02 | Verify configuration, error messages, operator key workflow and Maps scope. |
| DHI-09 | P1 6h | DHI-06, DHI-07 | Check accessibility, language, font scaling and usability. Record concrete findings. |
| DHI-10 | P0 7h | DHI-05, DHI-07, SID-10 | Repeat SID-10 after DHI-07. Verify build, platform claims, Android voice and client regression. |
| AAY-11 | P0 7h | AAY-08, AAY-09, AAY-10 | Resolve carried ASR/NLP defects. Deliver measured evidence to the integration lead. |
| DHI-11 | P0 7h | DHI-08, DHI-09, DHI-10 | Resolve carried client/layout defects and verify the exact candidate. |
| AAY-12 | P0 6h | AAY-11, SID-11, DHI-11 | Final voice and extraction regression plus rehearsal support. |
| DHI-12 | P0 6h | DHI-11, SID-11, AAY-11, SAR-11 | Final device, layout, preview, correction and recovery rehearsal. |

### Recheck earlier evidence in dependency order

1. After AAY-05, repeat DHI-05, then SID-09 with the verified recording contract.
2. After DHI-07, repeat SID-10 and SAR-10. Include the client, browser QA, repair revision and publication gate. Reconfirm SAR-11 if the runbook or deployment assumptions changed.
3. After all original work through the original integration checkpoint, refresh SID-11 metrics on the combined candidate. Reopen affected defects if results differ.
4. After AAY-11 and DHI-11, rerun AAY-12, DHI-12 and SAR-12 with the listed dependencies. Reconfirm SID-12 after the owner evidence has been assembled.
5. Preserve prior results as history. The pre-merge tracker listed six completed rows with explicitly named open prerequisites and SID-11 has the broader integration dependency. Rechecks do not erase previous work.

**Entry to the new schedule** Record a candidate revision, complete the carried work and list any approved external limitations. An unavailable live or device proof stays blocked for that release scope. Use the [master phase plan](MASTER_PHASE_PLAN.md) for sequencing and staffing.

## B. Proposed dependency graph

```mermaid
flowchart TD
    A[Original owner work and dependent rechecks] --> B[0 Baseline and proofs]
    B --> C[1 Merchant facts]
    C --> D[2 Speech and language]
    C --> E[3 Drafts and versions]
    D --> E
    E --> F[4 Rendering and repair]
    F --> G[5 Publishing and deployment]
    G --> H[6 Complete journeys and usability]
    H --> I[7 Release decision]
    B --> J[Optional component research]
    J --> K[Compare against default templates]
    F --> K
    K --> L[Separate activation decision]
```

The graph expresses dependencies. The component experiment can stay disabled through release. If activated, repeat the affected phases from rendering onward on the changed candidate. Each phase below closes only with its evidence, regardless of the calendar.

## Workstream 0 · Baseline and proof integrity

**Lead** Siddhesh. **Inputs** Original owner evidence, approved scope and a known revision.

| Package | Depends on | Actions and exit evidence |
|---|---|---|
| STAB-01 | Original handoff | Freeze the commit, classify local files, record OS, Python, Flutter, Dart, Node, browser, manifests and service modes. Reproduce from a clean candidate. Check generated schemas against Pydantic and note unavailable dependencies. |
| STAB-02 | STAB-01 | Map requirements to tests, file scopes and proof commands. Verify collection and distinguish PASS, FAIL, SKIPPED, BLOCKED and UNAVAILABLE. Check child exits in G0 and prerequisite skips in the verifier. Demonstrate with a controlled failing example that the release gate catches an incorrect result. |

**Exit** A reviewer can identify every suite, environment and exception supporting the candidate. Verification tooling changes need their own authorized scope.

## Workstream 1 · Merchant information

**Lead** Aayush. **Reviewer** Siddhesh. **Inputs** STAB-02 and the original defect regressions. These tasks broaden the initial fixes.

| Package | Depends on | Checks |
|---|---|---|
| STAB-03 | STAB-02 | Test ₹1,250 → 1250, Rs. 54,990 → 54990, ₹1,25,000 → 125000, ₹99.50 → 99.50, ₹१,२५० → 1250, ₹0 → 0, price on request → no invented amount. Include discounts, ranges, quantity pricing, spoken amounts and numerical product names. |
| STAB-04 | STAB-03 | Assert complete named product lists, count, currency and association. Cover overlapping matches, repeated products, distinct sizes, shared prices, corrections, missing amounts, specifications, durations and service charges. |
| STAB-05 | STAB-04 | Separate country codes, phone, WhatsApp, city, address, hours, overnight schedules and weekly closures. Missing information stays absent. Verify numbers never migrate between fields. |
| STAB-06 | STAB-03–05 | Mock swapped, invented and omitted facts, empty catalogs, unsupported categories, malformed JSON, partial corrections, timeout and quota responses. Preserve supported facts. Require structured issues for unresolved information and visible correction in Flutter. |
| STAB-07 | STAB-06 | Freeze evaluation partitions. Score field precision, recall, F1, exact catalog, price associations, category, contact, unsupported facts, omissions and appropriate abstention by locale and actual execution mode. |

**Proposed corpus** 500 independently annotated briefs or transcripts. Allocate 100 each to English, Hindi, Marathi, code-mixed and difficult/ambiguous cases as distinct primary groups. Maintain a held-out set, separate similar merchant families across splits and record locale for every difficult case. Distinguish typed from transcribed examples for academic reporting. Preserve historical fixtures.

**Scoring** Match each expected item at most once. An extra item contributes a false positive. An omitted item contributes a false negative. A swapped price fails the product-price pair. Record denominators and undefined values. Keep Unicode and merchant-specific punctuation meaningful. Count fallback after a live attempt under the actual returned source.

**Exit** Trace original input → transcript → spec → Flutter draft → visible HTML → JSON-LD → verified revision → published or stubbed bytes. Preserve each expected fact and its association at every applicable stage. Any fabricated amount or contact is a release blocker.

### AgentRouter for text and Sarvam AI for speech · Phases 2 and 3

Siddhesh and Aayush will evaluate AgentRouter for text extraction and use Sarvam AI for speech recognition. The current implementation still uses Groq. Confirm each provider's endpoint, authentication, model IDs, data handling and quota before sending approved examples. Plan separate server-side credentials (`AGENTROUTER_API_KEY` and `SARVAM_API_KEY`). Keep both out of Flutter, logs, Git and `GROQ_API_KEY`.

- **Merchant facts (STAB-06–07)** Confirm AgentRouter supports DeepSeek V4.1 Flash and JSON output. Evaluate it against the same frozen briefs as Groq and the offline fallback. Compare schema validity, product and price associations, omissions, invented facts and latency by locale. Exercise malformed JSON, timeouts and quota errors. Record the actual source of each result, including fallbacks.
- **Independent review** Verify Astra access separately and retain the task-level review evidence required by the [acceptance criteria](../../../VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md). Keep an unavailable review visible.
- **Speech (STAB-08–11)** Integrate Sarvam AI behind the existing `POST /v1/asr/transcribe` route. Verify Android WAV uploads, English, Hindi and Marathi hints, detected language, timeouts and retry behavior. Missing credentials and provider outages must return the documented failure without fabricating a transcript or silently switching providers. Keep simulation explicit. Measure word error rate and merchant facts on consented recordings before closing B-005 or B-017.

Before implementation, register the file scope and proof for the shared client and affected services. Preserve I-A3–I-A5, I-S1 and D-10. Verify a deliberate rollback to the previous configuration. Deterministic QA and repair remain independent of provider access.

## Workstream 2 · Speech and localization

**Lead** Aayush. **Device owner** Dhiren. **Inputs** STAB-07 and consented data for live work.

| Package | Depends on | Checks |
|---|---|---|
| STAB-08 | STAB-07, B-005 for live evidence | Begin with 20 annotated recordings per locale, 60 total, per the evaluator. Expand toward 200 utterances. Record consent, speaker split, language, noise, reference text, required business terms and retention policy. |
| STAB-09 | STAB-08 | Measure WER as substitutions plus deletions plus insertions divided by reference words. Report raw and normalized text rules, per-locale word totals, product, price, contact, name, address, category, corrections and detected language. Exclude simulator results from live quality. |
| STAB-10 | STAB-07, rechecked DHI-05 | Test Android emulator and physical device. Exercise first permission, denial, permanent denial, silence, interruption, backgrounding, unsupported platform, lost network, ASR failure and text recovery. Keep merchant edits intact. |
| STAB-11 | STAB-09, STAB-10 | Record service and client timeouts, provider retry duration, cancellation and duplicate-submit handling. Verify stable recovery. Reconcile actual limits against the documented 45-second ASR and 50-second client waits. |

Include quiet retail rooms, street noise, microphones, speech rates, regional accents, code mixing, pauses and spoken corrections. Report failed requests and excluded clips explicitly. Use [the existing evaluator](../../../scripts/evaluate_multilingual.py) with an approved manifest. Never present synthetic audio as live evidence.

**Exit** The team can show which languages work on which devices and modes, where accuracy is unknown and how a failed recording returns to an editable state.

## Workstream 3 · Flutter reliability and usability

**Lead** Dhiren. **Inputs** STAB-07 and STAB-11, with limits recorded for unavailable devices.

| Package | Depends on | Checks |
|---|---|---|
| STAB-12 | STAB-07, STAB-11 | Create, edit, save, close, reopen and generate. Verify every editable field and locale. Include blank drafts, long Unicode names, large catalogs, decimal prices, duplicates, nested edits and cancel. Saving an incomplete draft must preserve remaining issues. |
| STAB-13 | STAB-12 | Use disposable workspaces to simulate absent, empty, malformed and older JSON, missing fields, interrupted writes, unavailable directories, insufficient space, rapid saves and restart during save. Preserve recoverable data and show unsaved state. |
| STAB-14 | STAB-13 | Check the version scenarios below. Confirm preview, QA report, ID, HTML, locale, publication status and history stay associated. Verify independent older versions. |
| STAB-15 | STAB-14 | Exercise connection loss, malformed service replies, interrupted publication, repeated taps, navigation away, backgrounding, stale asynchronous responses and restart. A retry must act on the intended version. |
| STAB-16 | STAB-15 | Review narrow and landscape displays, large text, English/Hindi/Marathi clipping, tap targets, labels, focus, screen readers, contrast, dark mode, empty states, loading feedback and recovery messages. |

| Version exercise | Acceptance |
|---|---|
| V1 passes | Preview and publish V1 after a fresh server audit. |
| V1 fails and repair produces V2 | Preserve V1. Show the repaired V2 report and preview. Only eligible V2 can publish. |
| Merchant edits V1 | Produce an independent version with a new audit. V1 stays unchanged. |
| Repair fails | Preserve original, surface manual guidance and keep failing publication disabled. |

**Exit** A merchant can pause, resume, correct and complete a draft without losing facts or publishing a stale version.

## Workstream 4 · Rendering and verified repair

**Lead** Sarvesh. **Rendering** Dhiren. **Inputs** STAB-16, fixed corpus and existing component decision.

| Package | Depends on | Checks |
|---|---|---|
| STAB-17 | STAB-16 | Proposed matrix of five categories × three languages × two rendering modes × five widths × four content profiles = 600 combinations. Use 320, 375, 414, 768 and 1440 pixels. Cover minimal, typical, long/large and missing-optional profiles. Separate default acceptance from opt-in experimental failures. |
| STAB-18 | STAB-17 | Compare screenshots and DOM. Inspect overflow, overlap, headings, visibility, images, anchors, contact actions, product identities, empty sections, contrast, locale, metadata, prices and JSON-LD. Include keyboard, zoom and screen-reader review. |
| STAB-19 | STAB-18 | For each of 19 active rules record ID, purpose, severity, known violating fixture, clean fixture, false-positive case, manual or automatic outcome, before/after and re-audit. Keep D-19 separate from full WCAG assessment. |
| STAB-20 | STAB-19 | Compare business name, category, exact catalog, amounts, currency, contact, address, hours, language and intended links before and after repair. Reject fact-changing repairs and avoid storing unverified revisions. |
| STAB-21 | STAB-20 | Verify SQLite first occurrence, repeat, confirmed reuse, unsupported or stale patch, locking, corruption, unavailability, restart and separate merchants. Record actual reuse counts and timings. |

**Exit** Every supported default render preserves merchant facts. The optional component path remains off until its own comparison passes. Contrast and heading semantics requiring manual attention stay visible.

## Workstream 5 · Publishing and deployment

**Lead** Sarvesh. **Integration** Siddhesh. **Inputs** STAB-21 and appropriate hosts.

| Package | Depends on | Checks |
|---|---|---|
| STAB-22 | STAB-21, B-014 | Build and start all five images on an approved Docker host. Check fixed ports, health, non-root operation, shared generated/repaired volumes, SQLite persistence, restarts and missing configuration. Confirm browser availability for each claimed runtime. |
| STAB-23 | STAB-21, STAB-22 for container evidence | Verify passing, failing and unavailable QA, missing bundles, absent config, operator authorization, failed upload, invalidation timeout, repeat operation and repaired revision selection. Check exact audited bytes and successful completion before displaying success. |
| STAB-24 | STAB-22, STAB-23, B-006, B-016 | Human staging owner reviews Terraform formatting, validation and plan, approved configuration, publication, retrieval and rollback. Compare downloaded content with the audited bundle at `/storefronts/{version_id}/index.html`. No agent cloud mutation. |
| STAB-25 | STAB-23, STAB-24 for live release | Record HTTPS, operator key handling, log redaction, request IDs, limits, approved ingress, B-015 decision, backup, recovery, failure notification and responsible operator. |

Passing QA allows the upload attempt. A failed audit returns 409. Missing bundle returns 404. Unavailable or invalid QA must block upload. Check error codes against [the API contract](../../../VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md). Distinguish upload failure from a completed upload with incomplete invalidation so retries are understandable.

**Exit** Record a separate outcome for stubbed, container and live delivery. A blocked live exercise prevents a claim of staging readiness. The offline track can still collect its own evidence.

## Workstream 6 · Journeys, reliability and usability

**Lead** Siddhesh with all owners. **Inputs** STAB-25 for the claimed environment.

| Package | Depends on | Checks |
|---|---|---|
| STAB-26 | STAB-25 | Run the 15 seed journeys below and repeat each with the other input method for 30 combinations. Trace every version and compare merchant facts through delivery. Mark simulated publication and unavailable speech explicitly. |
| STAB-27 | STAB-26 | Replay service failures. ASR permits retry or typing. NLP requests corrections. Layout preserves the draft. QA failure/unavailability blocks publication. Failed repair preserves the original. Publication failure preserves the version. Storage failure indicates unsaved state. Restart recovers the available workspace. |
| STAB-28 | STAB-26 | Measure startup, capture/upload, ASR, NLP, rendering, browser startup, QA, repair, re-audit, publication, CDN availability and complete elapsed time. Separate user review and system time. Record sample counts, modes, cold/warm, median, p95 where meaningful, maximum, failures and raw timing source. |
| STAB-29 | STAB-27, STAB-28 | On an approved isolated system, exercise ordinary repeated and concurrent merchant workflows within configured limits. Observe memory, browser cleanup, temp storage, SQLite contention, version isolation, duplicate operations, restart recovery and capacity. Do not infer capacity beyond the measurements. |
| STAB-30 | STAB-26, STAB-27 | Proposed supervised study with 10–15 consenting representative users. Record assistance, failures, confusion, time, completion and feedback. Distinguish observed behavior from opinions and avoid population-wide claims. |

| Business | English | Hindi | Marathi |
|---|---|---|---|
| Bakery | E01 text | E02 voice | E03 voice |
| Clothing | E04 voice | E05 text | E06 voice |
| Electronics | E07 text | E08 voice | E09 text |
| Pharmacy | E10 voice | E11 text | E12 voice |
| Repair / tailoring / local service | E13 voice | E14 voice | E15 text |

**Study script** Create a business, correct a wrong price, add an item, change the page language, preview, interpret a QA warning, correct the problem, finish approved or clearly simulated publication and reopen an earlier revision. Capture independent completions against attempts and explain dropouts.

**Exit** Publish measured outcomes beside the [original goals](VOICEFRONT_HANDOFF_2027-01-01.md). The 30-day pilot is a subsequent observation window outside the engineering estimate.

## Workstream 7 · Freeze and acceptance

**Lead** Siddhesh. **Inputs** STAB-26–30 and disposition of all blockers.

| Package | Depends on | Checks |
|---|---|---|
| STAB-31 | STAB-26–30 | Triage all defects. Close confirmed fixes with regression evidence and independent review. Reopen any affected downstream check after a fix. Freeze the resulting commit. |
| STAB-32 | STAB-31 | Repeat required checks on that single commit. Separate skipped, unavailable, blocked and passed checks. Complete normal and backup rehearsals. |
| STAB-33 | STAB-32 | Assemble approved documentation, decision, team sign-off, academic tables, limitations, demonstration script, recovery guide and handoff. |

**Proposed severity policy** P0 covers incorrect merchant facts, data loss, incorrect publication and critical failure. P1 covers a broken primary journey or other major defect. Either blocks release. P2 requires explicit review of workaround and impact. P3 is tracked cosmetic or low-impact maintenance. Preserve original plan task priorities separately.

**Defect record** ID, severity, owner, revision, environment, mode, steps, expected, actual, impact, cause, fix, regression, related versions, reviewer and closure evidence.

**Proof record** Requirement, package, registered ID, allowed files, owner, dependency proofs, exact command, exit, expected outcome, measured result, skips, evidence location, blocking decision and next step.

## C. Final gates and ongoing maintenance

- **Development complete** Original tasks closed with evidence or approved external limitations. Record all P0 exceptions under the existing release policy. No known critical publishing or security defect.
- **Offline demo ready** Proposed additional gates include zero known P0/P1 product defects, preserved business facts, all required offline suites passing, honest fallback labels, browser QA, stubbed upload, recovery and rehearsed backup.
- **Live demo ready** Add claimed device and language evidence, live provider behavior and actual delivery evidence for any public URL shown as live.
- **Staging verified** Add runtime, infrastructure review, authorized staging, exact retrieved bytes, rollback and operational sign-off.
- **Pilot ready** Add consent, support, monitoring, denominator definitions and a recovery owner. Collect 30-day evidence separately.
- **Production decision** Review actual pilot errors, capacity, privacy, incidents, outstanding P2/P3 items and team acceptance. Never promote solely on test count.

**Regression cadence** Run focused checks per change, contract/schema and affected suites per integration, offline Python, Flutter and applicable browser checks per PR. Use approved nightly or manual windows for live evaluations. Before release repeat device, workflow, recovery, accessibility, performance, containers and applicable deployment proofs. Every confirmed defect gets permanent coverage.

**Test organization proposal** Preserve existing contract, E2E, evaluation, layout and security suites. Group new regression cases by pricing, catalog, multilingual input, merchant facts, version lifecycle and publication. Keep accessibility, reliability and performance results separately identifiable. Introduce paths only through authorized steps.

**Academic and operator handoff** Architecture, implemented versus deferred scope, API references, dataset provenance and splits, measured target comparison, WER, precision/recall/F1, accessibility findings, verified repairs and reuse, timing traces, deployment diagram, issue register, screenshots, recordings, demo and fallback scripts, rollback procedure and signed release decision.
