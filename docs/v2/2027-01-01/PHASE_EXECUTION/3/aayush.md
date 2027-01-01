# Phase 3 · Aayush · Speech and localization

[My phases](../../INDIVIDUAL_PLANS/aayush.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-3) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Merchant input and language quality** · Review `services/asr-service and services/nlp-service` within the authorized scope.

Check consent, speaker separation, WER and business terms.

## Independent preparation

Annotated transcripts and expected catalogs provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-08** · Requires STAB-07, B-005 for live evidence. Begin with 20 annotated recordings per locale, 60 total, per the evaluator. Expand toward 200 utterances. Record consent, speaker split, language, noise, reference text, required business terms and retention policy.
- **STAB-09** · Requires STAB-08. Measure WER as substitutions plus deletions plus insertions divided by reference words. Report raw and normalized text rules, per-locale word totals, product, price, contact, name, address, category, corrections and detected language. Exclude simulator results from live quality.

## Handoff to Dhiren

Run `python -m pytest services/nlp-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · The team can show which languages work on which devices and modes, where accuracy is unknown and how a failed recording returns to an editable state.
