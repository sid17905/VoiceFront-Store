# Aayush Phase 2 evidence - merchant information

Branch: Aayush
Revision measured before this commit: 8d73b9f
Environment: Windows, Python 3.11, repository .venv dependencies via PYTHONPATH
Mode: offline deterministic fallback plus mocked Groq client responses in tests; no live Groq key, quota or licensed audio supplied

## Registered checks (docs/proofs.json)

- STAB-03 - `python scripts/verify_step.py STAB-03` - GREEN. `python -m pytest services/nlp-service/tests/integration/test_merchant_information.py -q -k stab03` - 14 passed, 17 deselected. Covers ₹1,250 -> 1250, Rs. 54,990 -> 54990, ₹1,25,000 -> 125000, ₹99.50 -> 99.50, ₹१,२५० -> 1250, ₹0 -> 0, price on request -> no invented amount, discounts keep the stated MRP, ranges are preserved, quantity pricing, spoken amounts and numerical product names.
- STAB-04 - `python scripts/verify_step.py STAB-04` - GREEN. `python -m pytest services/nlp-service/tests/integration/test_merchant_information.py -q -k "stab03 or stab04"` - 21 passed, 10 deselected. Covers complete named product lists, count, currency and association; overlapping and repeated products, conflicting repeated prices, distinct sizes, shared-price splitting, partial corrections, missing amounts, specifications, durations and service charges.
- STAB-05 - `python scripts/verify_step.py STAB-05` - GREEN. `python -m pytest services/nlp-service/tests/integration/test_merchant_information.py -q -k "stab03 or stab04 or stab05"` - 26 passed, 5 deselected. Covers country codes, phone and WhatsApp separation, city, address, pincode, hours, overnight schedules, weekly closures, explicit shop names, category boundaries and no number migration between fields; missing information stays absent.
- STAB-06 - `python scripts/verify_step.py STAB-06` - GREEN. `python -m pytest services/nlp-service/tests/integration/test_merchant_information.py -q -k "stab03 or stab04 or stab05 or stab06"` - 31 passed. Covers mocked swapped, invented and omitted facts, empty catalogs, unsupported categories, malformed JSON, quota and timeout responses, partial corrections preserving supported facts, invented contact/location cleared with `{field, reason}` issues, and the NLP API returning structured `invalid_fields` for correction.

## Handoff regression

- `python -m pytest services/nlp-service/tests -q` - 72 passed in 1.56s (includes the 10-case gold set and 45 multilingual cases).
- `python scripts/verify_voice_regression.py` - 8/8 checks green. benchmark mode=fallback gold=10 multilingual=45 partitions={'development': 30, 'holdout': 15} counts={'text_fallback': 55, 'text_live': 0, 'audio_live': 0, 'audio_simulator': 0} audio=BLOCKED; evaluate-development 30/30, evaluate-holdout 15/15; latency audit PASS nlp=25/30s asr=45/50s.

## Failures, skips and limits

- No failures or skips in the STAB-03 to STAB-06 proofs or the handoff regression.
- STAB-06 visible correction in Flutter was verified only through the structured `invalid_fields` API contract; no Flutter device/Android run was available (B-018), so visible UI correction is not claimed.
- Live Groq extraction was not exercised; all provider behavior in STAB-06 is mocked. Audio and WER remain BLOCKED under B-005.
- Shared exit is not claimed by Aayush: STAB-03 depends on STAB-02, which is owned by Siddhesh, and the next dependent task is STAB-07 (Siddhesh).

## Files changed

- `services/nlp-service/core/schema_builder.py`
- `services/nlp-service/tests/integration/test_merchant_information.py`
- `docs/proofs.json` (STAB-03 to STAB-06 registration)
- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_2_EVIDENCE_2027-01-02.md`
