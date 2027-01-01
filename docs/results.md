# Evaluation results

Recorded on 2026-12-03; rerun and updated on 2026-12-24 and 2026-12-31. Report each run by input set, mode, and environment.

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


## Aayush ASR/NLP verification (AAY-03 to AAY-12)

Recorded on 2026-12-31 on branch `Aayush` using the repository `.venv` environment (Windows-10-10.0.26300-SP0, Python 3.11.0). Offline measurements are deterministic fallback checks, not production latency guarantees.

### Final automated regression

| Check | Command | Result |
|---|---|---|
| ASR suite | `python -m pytest tests -q` from `services/asr-service` | 36 passed, 1 warning in 1.27s |
| NLP suite | `python -m pytest tests -q` from `services/nlp-service` | 17 passed, 1 warning in 1.15s |
| Gold extraction | `python -m pytest tests/integration/test_schema_f1.py -q -s` from `services/nlp-service` | 7 passed, 1 warning in 1.06s |
| Voice contract | `python -m pytest tests/contract/test_voice_pipeline.py tests/contract/test_asr_contract.py -q` | 9 passed, 1 warning in 2.02s |
| Shared Groq client | `python scripts/check_invariants.py --rule I-A5` | PASS no direct Groq access (0 hits, allowed 0) |
| Secrets scan | `python scripts/check_invariants.py --rule secrets` | PASS no secrets in tracked source (0 hits, allowed 0) |

No Aayush-owned suite reported skipped tests in this run.

### Extraction metrics

Gold set: `data/seed/storefront_specs/gold/prompts.json`, mode `fallback`, n=10.

| Metric | Value |
|---|---:|
| Schema validity | 0.900 |
| Shop-name accuracy | 1.000 |
| Category accuracy | 1.000 |
| Product recall | 1.000 |
| Price agreement | 1.000 |

Multilingual fixture set: `data/seed/storefront_specs/multilingual.json`, mode `fallback`, n=45. All 45 fixture briefs were usable; shop, category, catalog, city, hours and no-invented-contact checks passed for each case (30/30 development and 15/15 holdout). The prior Hindi category miss for `hi-services-2` is fixed by checking service terms before apparel terms. Offline per-case traces were written to `.tmp/eval_development.json` and `.tmp/eval_holdout.json`.

### Voice handoff and error behavior

- Voice contract tests cover multipart `audio_file` uploads, `language` normalization (`en-IN`, `hi_IN`, `mr`), simulator transcript handoff into NLP via the `transcript` field, deterministic fallback extraction, and live ASR failure returning 503 `ASR_UPSTREAM_UNAVAILABLE` with no fabricated transcript.
- ASR rejects empty, corrupt and unsupported media with 400; enforces the 25 MB cap after reading even without a Content-Length header (413 `ASR_FILE_TOO_LARGE`); maps upstream timeout to 503; and requires explicit `ASR_MODE=simulator` with a warning label. Supported hints are en/hi/mr. IndicLID/IndicXlit remain documented as deferred.
- NLP returns 400 for empty or ambiguous prompt/transcript input and 422 above 4000 characters; `invalid_fields` entries are structured as `{field, reason}`; malformed model output, ungrounded model facts, upstream errors and explicit timeouts fall back with a labelled `llm` reason. The single shared Groq client is the only Groq call path.
- Timeout audit: NLP server 25 s / Flutter client 30 s; ASR upstream call 25 s / server 45 s / Flutter client 50 s. Audit status: `PASS`.

### Repeated latency measurements (offline fallback)

Repeated 30 times over the 45 multilingual fixtures (450 direct calls per locale) on Windows-10-10.0.26300-SP0 with Python 3.11.0.

| Path | English | Hindi | Marathi |
|---|---|---|---|
| Direct extraction | median 0.1303 ms, p95 0.3019 ms, max 332.492 ms | median 0.156 ms, p95 0.3669 ms, max 0.7382 ms | median 0.161 ms, p95 0.3686 ms, max 0.6879 ms |
| In-process endpoint (TestClient) | median 5.1017 ms, p95 6.2924 ms, max 38.0614 ms | median 6.3185 ms, p95 7.0851 ms, max 7.2252 ms | median 5.7365 ms, p95 6.8726 ms, max 7.6192 ms |
| Transcript normalization | 90 runs: median 0.0092 ms, p95 0.016 ms, max 0.3534 ms | | |

### Explicitly blocked checks

Audio WER and live Groq ASR/NLP comparisons are BLOCKED by B-005: no licensed/consented audio clips and no live Groq quota/key are available. No WER value is reported or fabricated. Live voice rehearsal remains blocked by B-005 and B-009 pending SID-11/DHI-11 inputs; only the deterministic simulator-to-fallback path and offline measurements are claimed.
