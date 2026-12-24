# Evaluation results

Recorded on 2026-12-03; rerun and updated on 2026-12-24. Report each run by input set, mode, and environment.

## Extraction

Run python -m pytest tests/integration/test_schema_f1.py -q -s from services/nlp-service.

| Metric | Offline gold set, 10 briefs |
|---|---:|
| Schema validity | 90% |
| Shop-name accuracy | 100% |
| Category accuracy | 100% |
| Product recall | 100% |
| Price agreement | 100% |

Shop-name accuracy was 0% in the December 3 baseline. The regression test and its threshold are unchanged.

The HTTP evaluator in scripts/evaluate_multilingual.py scored 5 of 5 synthetic holdout briefs as usable in each of English, Hindi, and Marathi in fallback mode. The separate development set scored 10 of 10 in English, 9 of 10 in Hindi, and 10 of 10 in Marathi. The Hindi miss was a category prediction. These briefs have explicit shop, product, price, city, and hours. Live language quality and accuracy on freeform audio still require measurement.

Contract verification on 2026-12-24 confirmed that `shop_id` is accepted for compatibility but ignored and not persisted by ASR or NLP, and that Flutter does not send it. Negative-path tests now cover missing, blank, and over-limit NLP input; non-empty structured `invalid_fields`; and invalid `version_id` values for QA and publish. Results: contract suite 59 passed, root suite 164 passed with 3 skipped, NLP suite 7 passed, and schema-drift check passed. Removal or persistence of `shop_id` remains a D-13 human decision.

## Browser QA and publish

Run RUN_BROWSER_PIPELINE=1 with Chromium and axe-core available, then run python -m pytest tests/e2e/test_versioned_publish.py -q. Set QA_CHROMIUM_CHANNEL=chrome to use locally installed Chrome.

The local HTTP publish test passed with real browser QA and stubbed AWS clients. It verified that failed or unavailable QA prevents upload, a passing upload is byte-identical to the preview, and a later audit reuses a verified repair. External and network resource requests are now aborted deterministically and recorded as findings. A direct run against `fixture-bad.html` produced 65 findings across five viewports; `fixture-good.html` produced 10 findings (broken-image and blocked-resource errors at each width) because its seed image still points to `via.placeholder.com`. The fixture was not edited.

Both opt-in tests passed on 2026-12-24 with `QA_CHROMIUM_CHANNEL=chrome` (`2 passed in 113.61s`). The browser matrix covered 15 category-language combinations at five widths and found no critical issues on those 75 renders. The standard Python suites reported 213 passed with three opt-in tests skipped (root 139, ASR 25, NLP 7, layout 2, QA 24, publish 16). Flutter static analysis, the chat-shell widget test, and Android ARM64 debug Kotlin compilation passed. After adding backend response-contract validation and tests, `flutter analyze --no-pub` reported no issues and all 8 Flutter tests passed. Compose configuration validation passed. The Docker daemon was unavailable for a Compose runtime smoke test.

## Release checks needing their own run

- Live Groq text and audio benchmarks. Supply at least 20 consented or licensed clips per language. Record WER and recovery of prices and contact information per language.
- Lighthouse lab scores and manual storefront review, including keyboard navigation, zoom, and screen-reader checks.
- Android device rehearsal and live S3/CloudFront publication for each language. This includes CDN latency and a byte comparison against the audited artifacts.
- A separate FAISS/CodeBERT comparison against verified SQLite repair reuse.
- Repository-wide Ruff lint and format cleanup. The focused syntax and correctness checks on changed Python files passed.
