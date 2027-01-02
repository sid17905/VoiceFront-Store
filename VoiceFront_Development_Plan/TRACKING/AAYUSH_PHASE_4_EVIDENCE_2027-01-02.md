# Aayush Phase 4 evidence - Flutter reliability and usability (briefs and review status)

Branch: Aayush
Revision measured before this commit: 4e0e200
Environment: Windows, Python 3.11, repository .venv dependencies via PYTHONPATH
Mode: offline deterministic fallback; no live Groq key

## Assignment delivered: one valid and one incomplete brief per locale

Created `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_4_BRIEFS_2027-01-02.json` with 6 briefs (valid and incomplete for en, hi, mr). Expected outcomes were recorded in the file before measurement; the measured offline fallback results were then added per brief.

Measured results (all 6 match the recorded expectation):

- en-valid: is_valid true, source fallback, shop "Sunrise Bakery", category food, product "Ragi bread" 125.0 INR, city Pune, hours ["9 AM to 6 PM"], no issues.
- en-incomplete: is_valid false, source fallback, shop "Sunrise Bakery" preserved, category food, products [], city null, hours [], issue {field: products, reason: no priced product found}.
- hi-valid: is_valid true, source fallback, shop "सूर्य बेकरी", category food, product "बाजरे की रोटी" 125.0 INR, city "पुणे", hours ["सुबह ९ से शाम ६ बजे"], no issues.
- hi-incomplete: is_valid false, source fallback, shop "सूर्य बेकरी" preserved, category food, products [], issue {field: products, reason: no priced product found}.
- mr-valid: is_valid true, source fallback, shop "सूर्य बेकरी", category food, product "नाचणीची भाकरी" 125.0 INR, city "पुणे", hours ["सकाळी ९ ते संध्याकाळी ६"], no issues.
- mr-incomplete: is_valid false, source fallback, shop "सूर्य बेकरी" preserved, category food, products [], issue {field: products, reason: no priced product found}.

The incomplete briefs keep the supported shop name and category, return no invented product or price, and expose a structured issue for the missing priced product.

## Independent review of STAB-12 to STAB-16

- STAB-12, STAB-13, STAB-14, STAB-15 and STAB-16 are owned by Dhiren and depend on STAB-07 and STAB-11 (Siddhesh). No STAB-12 to STAB-16 evidence file exists in this branch yet, so there is nothing to review; no discrepancy is reported and no result is claimed.
- Review remains pending Dhiren's evidence; the briefs above are provided so the same locale inputs can be used for draft, edit, save and reload checks.

## Handoff regression

- `python -m pytest services/nlp-service/tests -q` - exit 0, 72 passed in 1.57s.

## Failures, skips and limits

- No failures or skips in the brief measurement or the handoff regression.
- No Flutter/Android device run was available (B-018), so visible UI behavior is not claimed; only the offline NLP outputs were measured.

## Next eligible task

Phase 5 independent preparation: compare merchant facts before and after repair once STAB-19 and layout rendering evidence exist; review the fixed corpus and prepare the fact-comparison checklist.

## Files changed

- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_4_BRIEFS_2027-01-02.json`
- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_4_EVIDENCE_2027-01-02.md`
