# Evidence and dependencies

[Master](../MASTER_PHASE_PLAN.md) · [Earlier dependencies](../../../../VoiceFront_Development_Plan/INTEGRATION/DEPENDENCY_TRACKER.md) · [API contracts](../../../../VoiceFront_Development_Plan/INTEGRATION/API_CONTRACTS.md)

AAY rows retain the original prerequisites for reference. They are completed on the merged tracker. Use them to recheck regressions. The seven DHI rows are outstanding on main. The remaining IDs are proposals. An evidence owner coordinates the check with the module owner.

1. Recheck DHI-05 after AAY-05, then SID-09. Run DHI-06, DHI-07 and DHI-08 against the recorded interfaces. Repeat DHI-07 with the updated editor.
2. After DHI-07 repeat SID-10 and, with SID-09, SAR-10. Follow SAR-10 with SAR-11. Finish DHI-09 after DHI-06 and DHI-07, and DHI-10 after SID-10.
3. Refresh SID-11 after all original tasks through suffix 10. Complete DHI-11, then refresh AAY-12, DHI-12 and SAR-12 once each prerequisite is met. Assemble SID-12 last.
4. Research follows the release decision. Finish INT-04 before finalizing CMP-05, INT-08 before CMP-07 and INT-09 before CMP-08. Share observations across CMP and INT runs.

## Phase 0

Carry-forward · Reconcile existing evidence before assigning fixes.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| AAY-03 | Aayush | SID-02, SID-03 | Check model corrections, association and omitted items using BUG-003. Confirm structured issues. |
| AAY-04 | Aayush | AAY-03 | Add multilingual and edge fixtures for incorrect or extra catalog facts. Freeze expected outputs independently. |
| AAY-05 | Aayush | AAY-02 | Verify language hints, detected language, digit normalization, explicit simulator and unavailable upstream. |
| AAY-06 | Aayush | AAY-03, AAY-04 | Correct BUG-001, 002 and 004 in fallback. Repeat gold, development and holdout checks. |
| AAY-07 | Aayush | AAY-05, AAY-06 | Record licensed audio availability, actual text evaluation and per-mode counts. Flag B-005 if live runs unavailable. |
| AAY-08 | Aayush | AAY-05, AAY-06 | Verify unsupported, corrupt, empty, oversized and timed-out requests. Distinguish live from fallback. |
| AAY-09 | Aayush | AAY-02, AAY-05 | Verify transcript → spec → editable draft. Recheck with final AAY-06 behavior and Android evidence. |
| AAY-10 | Aayush | AAY-08, AAY-09 | Record latency distributions, retry behavior, timeouts and unavailable paths. |
| DHI-06 | Dhiren | AAY-03, AAY-06, DHI-02 | Reproduce BUG-005. Verify localized validation, required fields and nested edits. |
| DHI-07 | Dhiren | SID-04, SAR-04, DHI-02 | Verify repair revisions, fresh QA, preview, publication gating, save and reload. Repeat with DHI-06 integrated. |
| DHI-08 | Dhiren | SID-08, SID-05, DHI-02 | Verify configuration, error messages, operator key workflow and Maps scope. |
| DHI-09 | Dhiren | DHI-06, DHI-07 | Check accessibility, language, font scaling and usability. Record concrete findings. |
| DHI-10 | Dhiren | DHI-05, DHI-07, SID-10 | Repeat SID-10 after DHI-07. Verify build, platform claims, Android voice and client regression. |
| AAY-11 | Aayush | AAY-08, AAY-09, AAY-10 | Resolve carried ASR/NLP defects. Deliver measured evidence to the integration lead. |
| DHI-11 | Dhiren | DHI-08, DHI-09, DHI-10 | Resolve carried client/layout defects and verify the exact candidate. |
| AAY-12 | Aayush | AAY-11, SID-11, DHI-11 | Final voice and extraction regression plus rehearsal support. |
| DHI-12 | Dhiren | DHI-11, SID-11, AAY-11, SAR-11 | Final device, layout, preview, correction and recovery rehearsal. |

**Exit** · Integrate outstanding client work, rerun dependent checks and record remaining external limits. See the dependency tracker.

## Phase 1

Baseline and proof integrity · Requires phase 0 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-01 | Siddhesh | Original handoff | Freeze the commit, classify local files, record OS, Python, Flutter, Dart, Node, browser, manifests and service modes. Reproduce from a clean candidate. Check generated schemas against Pydantic and note unavailable dependencies. |
| STAB-02 | Siddhesh | STAB-01 | Map requirements to tests, file scopes and proof commands. Verify collection and distinguish PASS, FAIL, SKIPPED, BLOCKED and UNAVAILABLE. Check child exits in G0 and prerequisite skips in the verifier. Demonstrate with a controlled failing example that the release gate catches an incorrect result. |

**Exit** · A reviewer can identify every suite, environment and exception supporting the candidate. Verification tooling changes need their own authorized scope.

## Phase 2

Merchant information · Requires phase 1 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-03 | Aayush | STAB-02 | Test ₹1,250 → 1250, Rs. 54,990 → 54990, ₹1,25,000 → 125000, ₹99.50 → 99.50, ₹१,२५० → 1250, ₹0 → 0, price on request → no invented amount. Include discounts, ranges, quantity pricing, spoken amounts and numerical product names. |
| STAB-04 | Aayush | STAB-03 | Assert complete named product lists, count, currency and association. Cover overlapping matches, repeated products, distinct sizes, shared prices, corrections, missing amounts, specifications, durations and service charges. |
| STAB-05 | Aayush | STAB-04 | Separate country codes, phone, WhatsApp, city, address, hours, overnight schedules and weekly closures. Missing information stays absent. Verify numbers never migrate between fields. |
| STAB-06 | Aayush | STAB-03–05 | Mock swapped, invented and omitted facts, empty catalogs, unsupported categories, malformed JSON, partial corrections, timeout and quota responses. Preserve supported facts. Require structured issues for unresolved information and visible correction in Flutter. |
| STAB-07 | Siddhesh | STAB-06 | Freeze evaluation partitions. Score field precision, recall, F1, exact catalog, price associations, category, contact, unsupported facts, omissions and appropriate abstention by locale and actual execution mode. |

**Exit** · Trace original input → transcript → spec → Flutter draft → visible HTML → JSON-LD → verified revision → published or stubbed bytes. Preserve each expected fact and its association at every applicable stage. Any fabricated amount or contact is a release blocker.

## Phase 3

Speech and localization · Requires phase 2 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-08 | Aayush | STAB-07, B-005 for live evidence | Begin with 20 annotated recordings per locale, 60 total, per the evaluator. Expand toward 200 utterances. Record consent, speaker split, language, noise, reference text, required business terms and retention policy. |
| STAB-09 | Aayush | STAB-08 | Measure WER as substitutions plus deletions plus insertions divided by reference words. Report raw and normalized text rules, per-locale word totals, product, price, contact, name, address, category, corrections and detected language. Exclude simulator results from live quality. |
| STAB-10 | Dhiren | STAB-07, rechecked DHI-05 | Test Android emulator and physical device. Exercise first permission, denial, permanent denial, silence, interruption, backgrounding, unsupported platform, lost network, ASR failure and text recovery. Keep merchant edits intact. |
| STAB-11 | Siddhesh | STAB-09, STAB-10 | Record service and client timeouts, provider retry duration, cancellation and duplicate-submit handling. Verify stable recovery. Reconcile actual limits against the documented 45-second ASR and 50-second client waits. |

**Exit** · The team can show which languages work on which devices and modes, where accuracy is unknown and how a failed recording returns to an editable state.

## Phase 4

Flutter reliability and usability · Requires phase 3 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-12 | Dhiren | STAB-07, STAB-11 | Create, edit, save, close, reopen and generate. Verify every editable field and locale. Include blank drafts, long Unicode names, large catalogs, decimal prices, duplicates, nested edits and cancel. Saving an incomplete draft must preserve remaining issues. |
| STAB-13 | Dhiren | STAB-12 | Use disposable workspaces to simulate absent, empty, malformed and older JSON, missing fields, interrupted writes, unavailable directories, insufficient space, rapid saves and restart during save. Preserve recoverable data and show unsaved state. |
| STAB-14 | Dhiren | STAB-13 | Check the version scenarios below. Confirm preview, QA report, ID, HTML, locale, publication status and history stay associated. Verify independent older versions. |
| STAB-15 | Dhiren | STAB-14 | Exercise connection loss, malformed service replies, interrupted publication, repeated taps, navigation away, backgrounding, stale asynchronous responses and restart. A retry must act on the intended version. |
| STAB-16 | Dhiren | STAB-15 | Review narrow and landscape displays, large text, English/Hindi/Marathi clipping, tap targets, labels, focus, screen readers, contrast, dark mode, empty states, loading feedback and recovery messages. |

**Exit** · A merchant can pause, resume, correct and complete a draft without losing facts or publishing a stale version.

## Phase 5

Rendering and verified repair · Requires phase 4 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-17 | Dhiren | STAB-16 | Proposed matrix of five categories × three languages × two rendering modes × five widths × four content profiles = 600 combinations. Use 320, 375, 414, 768 and 1440 pixels. Cover minimal, typical, long/large and missing-optional profiles. Separate default acceptance from opt-in experimental failures. |
| STAB-18 | Dhiren | STAB-17 | Compare screenshots and DOM. Inspect overflow, overlap, headings, visibility, images, anchors, contact actions, product identities, empty sections, contrast, locale, metadata, prices and JSON-LD. Include keyboard, zoom and screen-reader review. |
| STAB-19 | Sarvesh | STAB-18 | For each of 19 active rules record ID, purpose, severity, known violating fixture, clean fixture, false-positive case, manual or automatic outcome, before/after and re-audit. Keep D-19 separate from full WCAG assessment. |
| STAB-20 | Aayush | STAB-19 | Compare business name, category, exact catalog, amounts, currency, contact, address, hours, language and intended links before and after repair. Reject fact-changing repairs and avoid storing unverified revisions. |
| STAB-21 | Sarvesh | STAB-20 | Verify SQLite first occurrence, repeat, confirmed reuse, unsupported or stale patch, locking, corruption, unavailability, restart and separate merchants. Record actual reuse counts and timings. |

**Exit** · Every supported default render preserves merchant facts. The optional component path remains off until its own comparison passes. Contrast and heading semantics requiring manual attention stay visible.

## Phase 6

Publishing and deployment · Requires phase 5 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-22 | Sarvesh | STAB-21, B-014 | Build and start all five images on an approved Docker host. Check fixed ports, health, non-root operation, shared generated/repaired volumes, SQLite persistence, restarts and missing configuration. Confirm browser availability for each claimed runtime. |
| STAB-23 | Sarvesh | STAB-21, STAB-22 for container evidence | Verify passing, failing and unavailable QA, missing bundles, absent config, operator authorization, failed upload, invalidation timeout, repeat operation and repaired revision selection. Check exact audited bytes and successful completion before displaying success. |
| STAB-24 | Sarvesh | STAB-22, STAB-23, B-006, B-016 | Human staging owner reviews Terraform formatting, validation and plan, approved configuration, publication, retrieval and rollback. Compare downloaded content with the audited bundle at `/storefronts/{version_id}/index.html`. No agent cloud mutation. |
| STAB-25 | Siddhesh | STAB-23, STAB-24 for live release | Record HTTPS, operator key handling, log redaction, request IDs, limits, approved ingress, B-015 decision, backup, recovery, failure notification and responsible operator. |

**Exit** · Record a separate outcome for stubbed, container and live delivery. A blocked live exercise prevents a claim of staging readiness. The offline track can still collect its own evidence.

## Phase 7

Journeys, reliability and usability · Requires phase 6 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-26 | Siddhesh | STAB-25 | Run the 15 seed journeys below and repeat each with the other input method for 30 combinations. Trace every version and compare merchant facts through delivery. Mark simulated publication and unavailable speech explicitly. |
| STAB-27 | Siddhesh | STAB-26 | Replay service failures. ASR permits retry or typing. NLP requests corrections. Layout preserves the draft. QA failure/unavailability blocks publication. Failed repair preserves the original. Publication failure preserves the version. Storage failure indicates unsaved state. Restart recovers the available workspace. |
| STAB-28 | Siddhesh | STAB-26 | Measure startup, capture/upload, ASR, NLP, rendering, browser startup, QA, repair, re-audit, publication, CDN availability and complete elapsed time. Separate user review and system time. Record sample counts, modes, cold/warm, median, p95 where meaningful, maximum, failures and raw timing source. |
| STAB-29 | Sarvesh | STAB-27, STAB-28 | On an approved isolated system, exercise ordinary repeated and concurrent merchant workflows within configured limits. Observe memory, browser cleanup, temp storage, SQLite contention, version isolation, duplicate operations, restart recovery and capacity. Do not infer capacity beyond the measurements. |
| STAB-30 | Dhiren | STAB-26, STAB-27 | Proposed supervised study with 10–15 consenting representative users. Record assistance, failures, confusion, time, completion and feedback. Distinguish observed behavior from opinions and avoid population-wide claims. |

**Exit** · Publish measured outcomes beside the original goals. The 30-day pilot is a subsequent observation window outside the engineering estimate.

## Phase 8

Freeze and acceptance · Requires phase 7 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| STAB-31 | Siddhesh | STAB-26–30 | Triage all defects. Close confirmed fixes with regression evidence and independent review. Reopen any affected downstream check after a fix. Freeze the resulting commit. |
| STAB-32 | Siddhesh | STAB-31 | Repeat required checks on that single commit. Separate skipped, unavailable, blocked and passed checks. Complete normal and backup rehearsals. |
| STAB-33 | Siddhesh | STAB-32 | Assemble approved documentation, decision, team sign-off, academic tables, limitations, demonstration script, recovery guide and handoff. |

**Exit** · The frozen revision has independent evidence, both rehearsals, a decision by environment and named owners for each open limitation.

## Phase 9

Pattern library · Requires phase 8 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| CMP-01 | Siddhesh | STAB-02 | Record scope, source permissions, review authority, allowed files and proof registration. Reproduce the inventory above. |
| CMP-02 | Dhiren + Siddhesh | CMP-01 | Resolve review/schema conflicts below. Demonstrate that invalid, unreviewed and duplicate candidates cannot enter selection. Preserve historical evidence. |
| CMP-03 | Dhiren | CMP-02 | Capture permitted fixtures offline. Prove repeatability, cache hits, browser fallback and rejection of unusable snapshots. |
| CMP-04 | Dhiren | CMP-03 | Label candidate regions, measure responsive structure and compare to reviewer annotations. Report precision and recall per role. |
| CMP-05 | Dhiren + Sarvesh | CMP-04 | Deduplicate and author distinct patterns. Validate locale, anchor and optional-data contracts and reviewer provenance. |
| INT-01 | Siddhesh | CMP-01 | Freeze identical permitted snapshots, environment, viewport and expected design labels. Record cold and warm baselines. |
| INT-02 | Sarvesh | INT-01, CMP-02 | Benchmark bounded asynchronous batches, per-site limits and conditional cache refresh. Use a browser pool only for dynamic pages. Check unchanged and modified sources. |
| INT-03 | Dhiren | INT-02, CMP-03 | Compare BeautifulSoup and selectolax on the same HTML. Inspect geometry with Playwright and CSS with tinycss2 where needed. Report extraction time and role accuracy. |
| INT-04 | Aayush | INT-03, CMP-04 | Group exact and structural duplicates. Record false matches, missed variants and distinct useful designs per source against reviewer labels. |

**Exit** · Only reviewed patterns with valid provenance, local anchors and independent labels enter the comparison.

## Phase 10

Comparative study · Requires phase 9 evidence for the claimed environment.

| Task | Evidence owner | Prerequisites | Deliverable |
|---|---|---|---|
| CMP-06 | Dhiren | CMP-05, STAB-07 | Build deterministic combination selection. Test conflicting anchors, tied scores, missing metadata, no valid combination and default fallback. |
| CMP-07 | Sarvesh | CMP-06, STAB-21 | Compare default, first-approved and ranked pages on identical merchant fixtures. Repeat QA, fact preservation, mobile and performance checks. |
| CMP-08 | Siddhesh and team | CMP-07, usability evidence | Review whether merchant outcomes improved. Keep disabled if evidence is inconclusive. After approval, repeat affected release checks and demonstrate rollback to the default setting. |
| INT-05 | Aayush | CMP-05, INT-04, STAB-07 | Filter by category, language, imagery and item count. Compare feature ranking with first-match selection and log rejected candidates. |
| INT-06 | Dhiren | INT-05, CMP-06 | Compare exhaustive search on small catalogs with a bounded beam. Reject broken anchors early. Record lost best matches, latency and fallback rate. |
| INT-07 | Dhiren | INT-04 | Check visual duplication offline using fixed screenshots and human labels. Compare with structural grouping alone. |
| INT-08 | Sarvesh | INT-06, INT-07, STAB-21 | Test ranking with and without prior aggregate QA outcomes. Exclude merchant data and holdout outcomes from tuning. Keep fresh QA mandatory. |
| INT-09 | Siddhesh | INT-08, CMP-07 | Run blinded holdout tasks on all three generation modes. Compare latency, accessibility, merchant success and design variety before CMP-08. |

**Exit** · Record human approval or keep templates enabled. Any activation requires rollback evidence and fresh rendering, QA and publishing checks.
