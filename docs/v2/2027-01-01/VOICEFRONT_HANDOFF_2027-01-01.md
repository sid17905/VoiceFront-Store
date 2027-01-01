# VoiceFront Store | Historical review at 1690391

[Plan index](README.md) · [Team assignments](MASTER_PHASE_PLAN.md)

**Snapshot date** 1 January 2027 (Asia/Kolkata) · **Reviewed revision** [1690391](https://github.com/sid17905/Voicefront-Store/tree/169039101bd3f5c2f1575c114ea7866fe33decc8) · **Release decision** PARTIAL

[Recovery and stabilization details](VOICEFRONT_STABILIZATION_2027-01-01.md) · [Website capture, processing and matching](VOICEFRONT_COMPONENT_MATCHING_2027-01-01.md)

## Priorities recorded at 1690391

1. Reproduce the pricing defects below before expanding the component library. A storefront advertised ₹3,499 headphones for ₹3 and a ₹54,990 laptop for ₹54. Both the visible page and JSON-LD contained the wrong amounts.
2. Close the 17 outstanding owner tasks, starting with AAY-03 and AAY-05. Use the dependency table in the plan to repeat integration checks whose inputs have changed.
3. Keep category templates as the default. The optional picker takes the first approved file in each section. The 59 harvester records contain just four distinct HTML/CSS pairs. Test whether reviewed combinations beat the default before switching.
4. Preserve separate decisions for an offline demo, a live merchant journey and a deployed pilot. No live speech quality, device, cloud or production sign-off is implied by this review.

## Resume in a future session

For the current assignments, read [the phase board](TRACKING/PROGRESS_TRACKER.md) and compare it with main. The counts below describe the earlier review only.

Read [invariants](../../INVARIANTS.md), [decisions](../../DECISIONS.md) and the [agent contract](../../AGENT_CONTRACT.md) before implementation. Check the actual candidate, local edits and proof registry.

```powershell
git status -sb
git rev-parse HEAD
git rev-parse origin/main
git diff --stat HEAD...origin/main
python scripts/verify_step.py --list
```

Use a fresh fetch when current remote status is needed. At review time local main was `3421c82`, two commits behind fetched main. PR #3 incorporated Sarvesh's SAR-09–12 evidence and five Terraform checks. The incoming diff was nine files, 346 insertions and five deletions. The whitespace check passed. Local `.claude/` and `.tmp/` were untracked, with limited access to a nested test temp directory. The baseline used an isolated export of the fetched commit. None of the code or component files examined differed between these two revisions.

When the local tracker predates the snapshot, use the pinned links below or `git show 1690391:VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`. Keep this report as dated evidence. For later handoffs record commit, owner, last green proof, failed/skipped checks, blockers, decision and next eligible task in the appropriate tracking step.

## Plan status

Source of counts is the [fetched tracker](https://github.com/sid17905/Voicefront-Store/blob/1690391/VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md), joined by task ID to the [daily sheets](../../../VoiceFront_Development_Plan/DAILY_EXECUTION) for priority. The [master plan](../../../VoiceFront_Development_Plan/MASTER_DAY_BY_DAY_PLAN.md) gives the original scope and effort.

| Owner | Completed | Open | Open P0 / P1 | Original hours still assigned |
|---|---:|---:|---:|---:|
| Siddhesh | 12/12 | 0 | 0 / 0 | 0 |
| Aayush | 2/12 | 10 | 6 / 4 | 62 |
| Dhiren | 5/12 | 7 | 4 / 3 | 44 |
| Sarvesh | 12/12 | 0 | 0 / 0 | 0 |
| **Team** | **31/48** | **17** | **10 / 7** | **106** |

Tracker progress is **64.6% by task count** and **178/284 = 62.7% by original estimated effort**. These are neither time sheets nor a product quality score. Of 35 P0 tasks, 25 are recorded complete. Of 13 P1 tasks, six are complete. Some open tasks have partial implementations. A completed owner row can still have an external blocker.

The original deadline is 6 January. Counting 1 January and excluding Sunday leaves five planned working days. Finishing the remaining estimates in that window would require 12.4 focused hours per day from Aayush and 8.8 from Dhiren. Replan using actual availability, preserve task IDs and carry forward unfinished work.

## Where the product stands

The intended journey is speech or text → structured merchant facts → merchant correction → localized page → browser audit and verified repair → preview → publication → reachable customer URL.

| Module | Evidence and remaining gap |
|---|---|
| M00 Baseline | Reproducible Python run on the fetched snapshot. Freeze and classify the final release tree separately. |
| M01 Contracts | 63 contract tests passed. Keep five services, fixed ports 8001–8005, Pydantic as schema authority and immutable version headers. Repeat with the final client. |
| M02 ASR | Offline checks cover validation and explicit simulation. Live multilingual accuracy and Android capture remain open. |
| M03 NLP | Typed extraction and fallback exist. Confirmed catalog defects block acceptance. |
| M04 Layout | Five categories and three locales. Default templates performed better on the measured metadata and link checks. |
| M05 QA | 19 documented rules, including ten axe and nine custom checks. Deterministic re-audit and SQLite reuse have recorded evidence. Manual accessibility checks remain. |
| M06 Publish | Stored version, fresh QA and exact-byte stubbed upload have evidence. Live S3 and CloudFront need a human-run smoke test. |
| M07 Flutter | Host-side evidence covers request contracts and selected widget behavior. Complete draft recovery, version lifecycle, device and accessibility work. |
| M08 Operations | Operator key, body limits and local storage have evidence. Resolve ingress and capacity decisions before deployment. |
| M09 Integration | Offline service and failure checks pass. Repeat the complete merchant journey, review skipped checks and address outstanding lint/format debt. |
| M10 Infrastructure | Compose configuration and static Terraform tests have evidence. Runtime and Terraform execution remain blocked. |
| M11 Release | Handover exists. Remaining P0s, final rehearsal and sign-off are open. |

## Measurements from this review

On a temporary export of `1690391` with Python 3.14.3, live configuration excluded and optional browser checks off, `python scripts/verify_step.py G0` exited 0. Each of nine suite exit codes was also 0. The temporary snapshot was discarded. The measured output is transcribed here.

| Suite | Passed | Skipped | Seconds |
|---|---:|---:|---:|
| ASR | 26 | 0 | 1.03 |
| NLP | 7 | 0 | 2.33 |
| Layout | 9 | 0 | 3.59 |
| QA | 39 | 0 | 2.44 |
| Publish | 35 | 0 | 1.93 |
| End-to-end | 14 | 4 | 12.33 |
| Contract | 63 | 0 | 12.40 |
| Layout and rendering safety | 49 | 0 | 0.80 |
| Security | 89 | 1 | 5.76 |
| **Total** | **331** | **5** | |

The skipped paths were two opt-in browser version tests, one browser integration checkpoint, Lighthouse and Docker availability. Do not add overlapping historical runs to the total. G0 writes a baseline report and exits zero even if a child suite fails. Inspect each suite. The verifier also returns zero for a prerequisite skip and its aggregate view can show that skip as green.

**Earlier recorded evidence** from [SID-12](../../../VoiceFront_Development_Plan/TRACKING/SID-12_FINAL_HANDOVER_EVIDENCE.md), [results](../../results.md) and [SAR-12](https://github.com/sid17905/Voicefront-Store/blob/1690391/VoiceFront_Development_Plan/TRACKING/SAR-12_FINAL_QA_PUBLISH_RELEASE_EVIDENCE.md) includes root 210 passed / 5 skipped before the incoming five checks, Flutter 17 passed with clean analysis, failure propagation 8 passed, system Chrome browser E2E 2 passed with stubbed AWS, schema drift and Compose configuration passing. SAR-12 reports 89 security passes and one skip, superseding the earlier 84 and one skip. These Flutter, browser and infrastructure runs were not repeated here.

## Defect register and reproduction

Severity is proposed for release triage. No fixes were made as part of this review. Use the [NLP builder](../../../services/nlp-service/core/schema_builder.py), [renderer](../../../services/layout-service/core/renderer.py) and [draft flow](../../../voicefront/lib/screens/chat_screen.dart) as starting points.

| ID and owner | Evidence | Required regression |
|---|---|---|
| BUG-001 P0 Aayush | Fallback input “Rahul Electronics in Pune sells Headphones Rs 3,499 and Laptop Rs 54,990.” returned valid with no issues. Rendered ₹3 and ₹54, JSON-LD 3.0 and 54.0. | Assert named pairs 3499 and 54990 in spec, visible page and structured data. Include grouped, fractional and Devanagari inputs. |
| BUG-002 P1 Aayush | “Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50.” produced Tea, Coffee, Tea for and Coffee for. All four reached the page. | Require exactly two named items at 20 and 50. Keep real variants distinct. |
| BUG-003 P0 Aayush | With the same cafe prompt and mocked model output, swapped prices, coffee omitted and empty catalog each returned valid without warnings. An invented tea price of 90 was correctly flagged. | Test product-to-price association, completeness, corrections and uncertainty. This measures the validator under controlled inputs, not live model error frequency. |
| BUG-004 P1 Aayush | Fallback case `hi-services-2` classified “कपड़ों की मरम्मत” as apparel. The expected category is services. | Preserve ₹545 and the merchant details while identifying the repair service. Add sale versus service pairs in each locale. |
| BUG-005 P1 candidate Dhiren | Code review only. Chat clears issues on edit return. Draft save can bypass validation used for generation. | Save an unresolved draft, restart, reopen, correct one field and verify unrelated warnings survive. Confirm behavior on device before labeling a confirmed bug. |
| BUG-006 P2 while opt-in Dhiren | The 15 selected component pages lacked descriptions and a target for `#hours`. Three services pages also lacked a target for `#products`. | Run the [component comparison](VOICEFRONT_COMPONENT_MATCHING_2027-01-01.md) before considering activation. |

The offline gold set returned valid on 9/10. Case six, Krishna Sweets, has no priced product and was flagged accordingly. Assess expected abstentions separately. The in-process NLP evaluator produced these **usable** counts on the existing synthetic dataset.

| Partition | English | Hindi | Marathi |
|---|---:|---:|---:|
| Development | 10/10 | 9/10 | 10/10 |
| Holdout | 5/5 | 5/5 | 5/5 |

Reproduce with the existing [multilingual evaluator](../../../scripts/evaluate_multilingual.py) and [fixture file](../../../data/seed/storefront_specs/multilingual.json). Use an isolated offline environment. Call `measure_text` on a fresh FastAPI TestClient per partition, forcing the builder's client factory to raise `GroqNotConfigured`. Check `mode=fallback` on every returned row. For BUG-001/002 pass the returned spec through `render(category, spec.model_dump(), get_palette(category))` and compare DOM text and JSON-LD. For BUG-003 mock the shared client's completion response, including retries, with the named product lists above. Preserve the originals. The Groq SDK was unavailable in the audit Python environment, so provider responses and exception types were simulated.

## Original academic goals versus available evidence

Source is the [project abstract, sections 2 and 11](../../procedure/VoiceFront_Store_PROJECT_ABSTRACT.md). These are historical objectives. New thresholds need baseline data and D-04 approval.

| Original objective | Evidence still needed |
|---|---|
| In-domain WER below 5% on 200 utterances | Licensed live clips. The ASR file named `test_wer.py` checks health and a simulator response. The real evaluator requires at least 20 clips per locale. |
| Field F1 above 0.90 on 500 gold transcripts | Compute precision and F1 including spurious products. The ten-brief test measures recall and agreement, uses ASCII normalization and cannot support the full claim. |
| WCAG 2.2 AA pass rate above 99% | Define denominator, use browser checks and manual assessment. The standalone WCAG test checks selected HTML markers. D-19 means no critical violations, which is a narrower claim. |
| Creation below five minutes | Time capture through first usable public URL, with merchant review time separated. The current stopwatch measures extraction and rendering. |
| Average repair below 800 ms | Measure full detection, repair and re-audit separately from local fixer median. Report the actual SQLite strategy. |
| Core Web Vitals | Collect Lighthouse lab evidence and separate real-user measurements. The CLI test is opt-in. |
| Post-publish errors below 0.5% | A defined denominator and a consented, monitored 30-day pilot. |
| NPS above 65 and task completion above 90% | Document study design, participants, independent completions and uncertainty. |
| 50 MVP QA rules | Release scope currently lists 19 active rules. Expand only by an explicit scope decision. |

## Open issues and decisions

| Reference | Owner and next evidence |
|---|---|
| B-001 | Siddhesh classifies local changes and freezes an attributable candidate. |
| B-003 | Sarvesh pins the browser runtime. Explicit system Chrome has historical evidence. |
| B-005 | Aayush obtains licensed recordings, approved live access and per-language results. |
| B-006 | Human operator and Sarvesh verify staged publication, retrieval and rollback. |
| B-007 | Siddhesh confirms actual team capacity and revises dates. |
| B-008 | Scope owner distinguishes implementation from earlier research proposals. |
| B-014 | Sarvesh proves container startup, health and persistence on a Docker-capable host. |
| B-015 | Siddhesh and operations decide trusted ingress and rate limiting for the deployment model. |
| B-016 | Approved host runs Terraform formatting, validation and plan review. Human-only cloud changes. |
| D-08 and D-13 | Resolve scrape header terminology and accepted-but-ignored `shop_id` before changing contracts. |
| D-06 and I-T1 | Resolve component review and inventory constraints before promotion. See the matching guide. |

Use [current blocker evidence](https://github.com/sid17905/Voicefront-Store/blob/1690391/VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md) ahead of stale summaries. The master closing section and earlier acceptance table still mention open SAR items. The README still generalizes fallback behavior and describes multilingual voice as out of scope. Live ASR fails explicitly and D-11 targets English, Hindi and Marathi. Reconcile calendar weekday mismatches and evidence dates at the next permitted documentation update.

Keep accounts, roles, multi-tenancy, a server shop database, PostgreSQL, Redis, Next.js, Maps, IndicLID/IndicXlit/IndicBERT, FAISS/CodeBERT, LLM repair, k-NN and the 50-rule expansion outside the current stabilization commitment. The existing storage model is device JSON, immutable filesystem bundles, SQLite QA history and verified patches, plus published S3 artifacts. Contrast and heading semantics can require manual review. No load-capacity claim or custom-domain deployment follows from these tests.
