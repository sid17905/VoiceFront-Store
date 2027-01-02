# Aayush Phase 3 evidence - speech and localization (blocked live; independent preparation)

Branch: Aayush
Revision measured before this commit: 6746db7
Environment: Windows, Python 3.11, repository .venv dependencies via PYTHONPATH
Mode: offline deterministic fallback and static review of the approved text sample; no licensed audio, no live Groq key or quota

## Dependency status

- STAB-08 (annotated recordings, consent, speaker split, language, noise, reference text, required business terms, retention policy) is BLOCKED: it requires STAB-07 (Siddhesh, not present in this branch) and B-005 for live evidence (no licensed/consented recordings and no live Groq quota/key in the repository or environment).
- STAB-09 (WER measurement) is BLOCKED: it requires STAB-08.
- Neither STAB-08 nor STAB-09 is registered in `docs/proofs.json`; no green result is claimed for either step.
- Per the Phase 3 instruction for an unavailable input, the cases were reviewed against the previous approved sample and the dependent live run is marked blocked.

## Independent preparation completed

### Approved sample reviewed

`data/seed/storefront_specs/multilingual.json` - 45 approved text cases: 15 per locale (en, hi, mr), each locale with 10 development and 5 holdout cases; categories food, apparel, electronics, pharmacy, services.

### 60-slot annotation plan

Created `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_3_ANNOTATION_PLAN_2027-01-02.json`: 60 slots, 20 per locale, with every field required by STAB-08 recorded per slot:

- 45 slots map 1:1 to the 45 approved multilingual cases (30 development, 15 holdout). Reference text is the approved brief; required business terms are the expected shop name, product name, price (ASCII digits), city and hours.
- 15 slots (5 per locale) are expansion designs covering spoken correction, street noise, code mixing, overnight schedule with weekly closure, and missing optional information (city and hours absent).
- Per slot: `slot_id`, `locale`, `partition`, `source_case_id`, `scenario`, `reference`, `required_terms`, `expected_outcome`, `speaker_planned`, `noise`, `language_mixing`, `speech_rate`, `microphone_planned`, `consent_status`, `consent_id`, `retention_policy`, `recording_present`, `file`, `media_type`.
- Consent: every slot has `consent_status: "pending_no_recording"` and `consent_id: null`; no recording exists and `recording_present` is `false` for all 60 slots.
- Speaker split: 2 planned speakers per locale (en-A/en-B, hi-A/hi-B, mr-A/mr-B), 10 slots each.
- Noise plan: 54 quiet retail room, 3 street noise, 3 indoor background chatter.
- Retention policy (recorded per slot): no audio persisted by services (stateless); evaluation clips retained only with signed consent in the approved evaluation store, opt-in only, delete on consent withdrawal or after evaluation.
- Expansion toward 200 utterances: 140 additional slots (about 47 per locale) to cover quiet retail rooms, street noise, microphones, speech rates, regional accents, code mixing, pauses and spoken corrections with the same fields; not yet drafted.

### Measured sanity checks on the plan (offline)

- Rows: 60 total; 20 en, 20 hi, 20 mr; partitions 30 development, 15 holdout, 15 expansion.
- Evaluator fields present on all rows (`locale`, `file`, `reference`, `required_terms`, `media_type`).
- Every required term is present in its normalized reference text.
- `recording_present` is true for 0 rows; all consent statuses are pending.

### Per-locale reference word totals (normalized)

- en: 224 words across the 15 approved cases; 295 words across the planned 20 slots.
- hi: 290 words across the 15 approved cases; 379 words across the planned 20 slots.
- mr: 242 words across the 15 approved cases; 317 words across the planned 20 slots.
- Raw and normalized word counts are equal for these fixtures; digit normalization changes glyphs, not word count.

### STAB-09 WER and reporting rules prepared

- WER = (substitutions + deletions + insertions) / reference words, with reference words counted after the stated normalization.
- Raw text rule: verbatim ASR transcript against verbatim reference, with case, punctuation and digit script as returned.
- Normalized text rule (as implemented in `scripts/evaluate_multilingual.py` `normalized`): map every decimal character to its ASCII digit via `unicodedata.decimal`, apply `casefold()`, collapse whitespace to single spaces; punctuation is retained.
- Report per locale: reference word totals, raw and normalized WER, product, price, contact, name, address, category, corrections and detected language.
- Exclude simulator results from live quality: `measure_audio` raises when `result["mode"] != "live"`.
- Evaluator contract notes: `--audio-manifest` expects a JSON list with `locale`, `file`, `reference`, `required_terms` and optional `media_type`; it requires at least 20 annotated clips per locale; it needs `jiwer`; it paces requests 6.2 seconds apart.

## Handoff regression

- `python -m pytest services/nlp-service/tests -q` - exit 0, 72 passed in 1.54s.

## Failures, skips and limits

- No live audio, WER, speaker or noise measurement was possible: B-005 remains open (no licensed/consented recordings or live Groq quota/key).
- Live rehearsal remains blocked under B-017; Android device evidence remains blocked under B-018.
- No synthetic audio is presented as live evidence; the plan contains no recordings.

## Next eligible task

Phase 4 independent preparation: provide one valid and one incomplete brief per locale, and review STAB-12 to STAB-16 from the merchant input and language quality perspective when their evidence exists.

## Files changed

- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_3_ANNOTATION_PLAN_2027-01-02.json`
- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_3_EVIDENCE_2027-01-02.md`
