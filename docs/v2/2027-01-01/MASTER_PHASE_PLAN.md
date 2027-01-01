# Team plan · 1 January 2027

[Home](README.md) · [Progress](TRACKING/PROGRESS_TRACKER.md)

| Phase | Work | First package |
|---|---|---|
| 0 | Carry-forward | DHI-06 |
| 1 | Baseline and proof integrity | STAB-01 |
| 2 | Merchant information | STAB-03 |
| 3 | Speech and localization | STAB-08 |
| 4 | Flutter reliability and usability | STAB-12 |
| 5 | Rendering and verified repair | STAB-17 |
| 6 | Publishing and deployment | STAB-22 |
| 7 | Journeys, reliability and usability | STAB-26 |
| 8 | Freeze and acceptance | STAB-31 |
| 9 | Pattern library | CMP-01 |
| 10 | Comparative study | INT-05 and INT-07 |

## Parallel assignments

Open any assignment for inputs, individual checks and the handoff. Start each phase from the previous approved examples. Prepare independent reviews in parallel, then run dependent checks on one integrated candidate in [dependency order](INTEGRATION/DEPENDENCY_TRACKER.md).

| Phase | Aayush | Dhiren | Sarvesh | Siddhesh |
|---|---|---|---|---|
| [0](INTEGRATION/DEPENDENCY_TRACKER.md#phase-0) | [Reproduce BUG-001 to BUG-003 on the merged revision. Keep B-005 and B-017 open for live evidence.](PHASE_EXECUTION/0/aayush.md) | [Check origin/Dhiren including 15cadb5 before scheduling missing work. Inventory DHI-06 through DHI-12.](PHASE_EXECUTION/0/dhiren.md) | [Repeat the SAR-10 release path on the revised client and refresh SAR-11 and SAR-12.](PHASE_EXECUTION/0/sarvesh.md) | [Recheck the voice handoff and SID-09 through SID-12 after the dependent client changes.](PHASE_EXECUTION/0/siddhesh.md) |
| [1](INTEGRATION/DEPENDENCY_TRACKER.md#phase-1) | [Document the mode and provenance of the evaluation sets.](PHASE_EXECUTION/1/aayush.md) | [Record the Flutter toolchain and available devices.](PHASE_EXECUTION/1/dhiren.md) | [Check browser and container prerequisites independently.](PHASE_EXECUTION/1/sarvesh.md) | [Match the candidate to the proof registry and inspect all child exits.](PHASE_EXECUTION/1/siddhesh.md) |
| [2](INTEGRATION/DEPENDENCY_TRACKER.md#phase-2) | [Supply exact product associations and expected corrections.](PHASE_EXECUTION/2/aayush.md) | [Preserve unrelated warnings when correcting a single amount.](PHASE_EXECUTION/2/dhiren.md) | [Check currency agreement in DOM and JSON-LD.](PHASE_EXECUTION/2/sarvesh.md) | [Calculate false positives and omissions from a frozen holdout.](PHASE_EXECUTION/2/siddhesh.md) |
| [3](INTEGRATION/DEPENDENCY_TRACKER.md#phase-3) | [Check consent, speaker separation, WER and business terms.](PHASE_EXECUTION/3/aayush.md) | [Record Android recovery from denied permissions or network loss.](PHASE_EXECUTION/3/dhiren.md) | [Review service availability and the missing-provider response.](PHASE_EXECUTION/3/sarvesh.md) | [Compare retry timing to client cancellation and flag duplicate submissions.](PHASE_EXECUTION/3/siddhesh.md) |
| [4](INTEGRATION/DEPENDENCY_TRACKER.md#phase-4) | [Provide one valid and one incomplete brief per locale.](PHASE_EXECUTION/4/aayush.md) | [Save, restart, reopen and correct a draft. Check revision isolation.](PHASE_EXECUTION/4/dhiren.md) | [Verify QA reports against the intended version after repair.](PHASE_EXECUTION/4/sarvesh.md) | [Trace the draft through each service response and check stale replies.](PHASE_EXECUTION/4/siddhesh.md) |
| [5](INTEGRATION/DEPENDENCY_TRACKER.md#phase-5) | [Independently compare merchant facts before and after repair.](PHASE_EXECUTION/5/aayush.md) | [Review narrow screens and missing anchor targets across both modes.](PHASE_EXECUTION/5/dhiren.md) | [Audit rule coverage, manual outcomes and SQLite patch reuse.](PHASE_EXECUTION/5/sarvesh.md) | [Cross-check sampled screenshot findings against automated results.](PHASE_EXECUTION/5/siddhesh.md) |
| [6](INTEGRATION/DEPENDENCY_TRACKER.md#phase-6) | [Check service health and explicit unavailable responses.](PHASE_EXECUTION/6/aayush.md) | [Trace the publish button and recovery for a missing bundle.](PHASE_EXECUTION/6/dhiren.md) | [Compare audited bytes to the stub upload and list human staging prerequisites.](PHASE_EXECUTION/6/sarvesh.md) | [Coordinate ingress decisions and rollback evidence for each environment.](PHASE_EXECUTION/6/siddhesh.md) |
| [7](INTEGRATION/DEPENDENCY_TRACKER.md#phase-7) | [Trace voice accuracy and input latency across E01–E15.](PHASE_EXECUTION/7/aayush.md) | [Observe corrections and task completion with consenting merchants.](PHASE_EXECUTION/7/dhiren.md) | [Observe browser cleanup and revision isolation on repeat runs.](PHASE_EXECUTION/7/sarvesh.md) | [Join service timings and run the end-to-end failure checklist.](PHASE_EXECUTION/7/siddhesh.md) |
| [8](INTEGRATION/DEPENDENCY_TRACKER.md#phase-8) | [Recheck the pricing cases and supply measured voice limitations.](PHASE_EXECUTION/8/aayush.md) | [Rehearse the standard and backup client journeys.](PHASE_EXECUTION/8/dhiren.md) | [Verify the published artifact and prepare recovery instructions.](PHASE_EXECUTION/8/sarvesh.md) | [Freeze one candidate and collect independent sign-off by release scope.](PHASE_EXECUTION/8/siddhesh.md) |
| [9](INTEGRATION/DEPENDENCY_TRACKER.md#phase-9) | [Annotate section roles without seeing predicted labels.](PHASE_EXECUTION/9/aayush.md) | [Author original patterns and compare DOM features with annotations.](PHASE_EXECUTION/9/dhiren.md) | [Measure cache reuse and review duplicates against screenshots.](PHASE_EXECUTION/9/sarvesh.md) | [Freeze permissions, benchmark inputs and approval rules.](PHASE_EXECUTION/9/siddhesh.md) |
| [10](INTEGRATION/DEPENDENCY_TRACKER.md#phase-10) | [Compare eligible matches for Marathi menus and large electronics catalogs.](PHASE_EXECUTION/10/aayush.md) | [Evaluate selection consistency, ties and template fallback.](PHASE_EXECUTION/10/dhiren.md) | [Run blind comparisons on identical fixtures and summarize QA findings.](PHASE_EXECUTION/10/sarvesh.md) | [Compare merchant outcomes and record the decision to activate or defer.](PHASE_EXECUTION/10/siddhesh.md) |

## Effort estimate

The prior proposals allocated 24 working days for stabilization and 26 for research. Reuse the same language cases, browser captures and holdout labels across the linked packages. With four people at six focused hours each, the proposed 30 working days allow 720 person-hours after phase 0. Confirm capacity under B-007. Split that budget into 384 hours for phases 1–8 and 336 for phases 9–10. Treat these figures as estimates and revise them if proof or review work exceeds capacity.

Budget 16 focused working days for stabilization and 14 for optional research after the original work. This planning estimate assumes four available contributors, shared fixtures and parallel reviews. Revisit it after baseline measurements. External approvals and the pilot remain separate.
