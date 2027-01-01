# Experiment register

[Methods and benchmark design](../VOICEFRONT_COMPONENT_MATCHING_2027-01-01.md) · [Review sequence](../INTEGRATION/DEPENDENCY_TRACKER.md#phase-9)

| Experiment | Owner | Input | Comparison |
|---|---|---|---|
| INT-01 | Siddhesh | CMP-01 | Freeze identical permitted snapshots, environment, viewport and expected design labels. Record cold and warm baselines. |
| INT-02 | Sarvesh | INT-01, CMP-02 | Benchmark bounded asynchronous batches, per-site limits and conditional cache refresh. Use a browser pool only for dynamic pages. Check unchanged and modified sources. |
| INT-03 | Dhiren | INT-02, CMP-03 | Compare BeautifulSoup and selectolax on the same HTML. Inspect geometry with Playwright and CSS with tinycss2 where needed. Report extraction time and role accuracy. |
| INT-04 | Aayush | INT-03, CMP-04 | Group exact and structural duplicates. Record false matches, missed variants and distinct useful designs per source against reviewer labels. |
| INT-05 | Aayush | CMP-05, INT-04, STAB-07 | Filter by category, language, imagery and item count. Compare feature ranking with first-match selection and log rejected candidates. |
| INT-06 | Dhiren | INT-05, CMP-06 | Compare exhaustive search on small catalogs with a bounded beam. Reject broken anchors early. Record lost best matches, latency and fallback rate. |
| INT-07 | Dhiren | INT-04 | Check visual duplication offline using fixed screenshots and human labels. Compare with structural grouping alone. |
| INT-08 | Sarvesh | INT-06, INT-07, STAB-21 | Test ranking with and without prior aggregate QA outcomes. Exclude merchant data and holdout outcomes from tuning. Keep fresh QA mandatory. |
| INT-09 | Siddhesh | INT-08, CMP-07 | Run blinded holdout tasks on all three generation modes. Compare latency, accessibility, merchant success and design variety before CMP-08. |

## Recording a result

Use a common revision, machine, viewport and holdout set. For each run save the sample count, median, p95 when meaningful, failures, review minutes and accepted patterns. Report bandwidth and browser launches separately. Record why an alternative was retained or discarded.

Compare the default template, first eligible sections and ranked sections on the same merchant inputs. For a five-candidate shortlist in each of four roles, 625 combinations remain before pruning. This is an illustrative search size. Measure actual candidates and elapsed time. Any heavy dependency requires an I-A7 decision. Keep unreviewed inputs out of the runtime library.
