# Aayush Phase 0 evidence - 2027-01-02

Branch: Aayush
Revision measured before this commit: db01785
Environment: Windows, Python 3.11, repository .venv dependencies via PYTHONPATH
Mode: offline deterministic fallback; no live Groq key or licensed audio supplied

BUG-001, BUG-002, BUG-003 and BUG-004 reproduction and regressions:

- AAY-03: python scripts/verify_step.py AAY-03 - GREEN, 19 passed. Swapped, omitted and invented catalog facts produce field/reason issues.
- AAY-04: python scripts/verify_step.py AAY-04 - GREEN, 34 passed. 45 multilingual cases: 30 development / 15 holdout, 15 per locale, all usable in fallback.
- AAY-05: python scripts/verify_step.py AAY-05 - GREEN, 34 passed in ASR mode tests. Language hints, detected language, digit normalization, explicit simulator and unavailable upstream verified.
- AAY-06: python scripts/verify_step.py AAY-06 - GREEN, 41 passed in NLP suite. Grouped, fractional and Devanagari prices, exact catalogs and Hindi/Marathi service categories preserved.
- AAY-07: python scripts/verify_step.py AAY-07 - GREEN, 5 passed. Benchmark fallback: gold 10, multilingual 45 (30 development / 15 holdout), execution counts text fallback 55, text live 0, audio live 0, audio simulator 0. Evaluator: development 30/30 and holdout 15/15 usable in fallback. Audio/WER remains BLOCKED under B-005.
- AAY-08: python scripts/verify_step.py AAY-08 - GREEN, 7 passed in test_voice_errors.py. Corrupt, empty, unsupported and oversized ASR; live 503 and timeout; empty and oversized NLP; malformed JSON, quota, timeout and unsupported category covered.
- AAY-09: python scripts/verify_step.py AAY-09 - GREEN, 5 passed in test_voice_pipeline.py. Multipart language normalization, simulator transcript to NLP fallback and live 503 no-fabrication verified. Android evidence remains B-018.
- AAY-10: python scripts/verify_step.py AAY-10 - GREEN, 4 passed. Timeout audit PASS: NLP 25 s server / 30 s client; ASR 45 s server / 50 s client.
- AAY-11: python scripts/verify_step.py AAY-11 - GREEN, verify_voice_regression.py --core 4/4 checks green.
- AAY-12: python scripts/verify_step.py AAY-12 - GREEN, verify_voice_regression.py 8/8 checks green.

Remaining limits: B-005 (licensed audio and approved live key/quota unavailable; WER and live comparisons not claimed), B-017 (live rehearsal blocked), B-018 (Android evidence unavailable).
