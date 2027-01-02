# Aayush Phase 1 independent review - evaluation provenance and modes

Branch: Aayush
Revision measured before this commit: 9c179e8
Environment: Windows, Python 3.11, repository .venv dependencies via PYTHONPATH

## Evaluation sets

- Gold set: data/seed/storefront_specs/gold/prompts.json, 10 English prompts, frozen in the repository.
- Multilingual set: data/seed/storefront_specs/multilingual.json, 45 cases. Partitions: 30 development and 15 holdout. Locales: 15 English, 15 Hindi and 15 Marathi. Each locale has 10 development and 5 holdout cases. Categories cover food, apparel, electronics, pharmacy and services.
- Provenance checks in tests/contract/test_voice_evaluation.py assert unique IDs, required fields, expected INR currency, partition counts and locale counts. Result: 5 passed.

## Mode and measured text results

The measurement ran deterministic fallback only. The benchmark deliberately removes the provider key and marks the live path NOT_RUN_OFFLINE_BENCHMARK.

Measured benchmark output:

- mode: fallback
- gold: sample_count 10; schema_validity 0.9; shop_name_accuracy 1.0; category_accuracy 1.0; product_recall 1.0; price_agreement 1.0; median 0.24 ms; p95 358.613 ms.
- multilingual: sample_count 45; usable 45; development 30; holdout 15. Each locale measured 15/15 usable in fallback (English median 0.209 ms, Hindi 0.232 ms, Marathi 0.159 ms).
- execution_counts: text_fallback 55; text_live 0; audio_live 0; audio_simulator 0.
- audio: BLOCKED under B-005 because no licensed clips and no live Groq quota/key were supplied; WER was not measured.
- offline evaluator: development 30/30 usable, holdout 15/15 usable, all modes fallback, audio status BLOCKED.

## Dependency status

Shared Phase 1 exit is not claimed by Aayush. STAB-01 and STAB-02 are owned by Siddhesh and remain outside this branch's independent review. No live result, WER or unavailable dependency is reported as passed.
