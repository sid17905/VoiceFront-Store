# Aayush Phase 5 evidence - rendering and verified repair (blocked on STAB-19; independent preparation)

Branch: Aayush
Revision measured before this commit: 533d59e
Environment: Windows, Python 3.11; layout renderer run with system Python (jinja2 3.1.6) plus repository .venv site-packages; Playwright is not installed
Mode: offline rendering and QA repair logic with deterministic detection stub; no browser audit, no live key

## Dependency status

- STAB-20 (compare merchant facts before and after repair) is BLOCKED: it requires STAB-19 (Sarvesh), which is not present in this branch. STAB-20 is not registered in `docs/proofs.json`; no green result is claimed.
- Independent preparation was completed per the Phase 5 instruction using the rendered output and the existing QA repair code, with expected facts recorded before comparison.

## STAB-20 fact comparison checklist

Fields to compare before and after repair and where each appears in the default rendered HTML:

- Business name: `<title>`, JSON-LD `name`, visible header text.
- Category: JSON-LD `@type` (FoodEstablishment for food).
- Exact catalog: JSON-LD `hasOfferCatalog.itemListElement[].itemOffered.name` and visible product names.
- Amounts: JSON-LD `price` and visible price text.
- Currency: JSON-LD `priceCurrency` and visible currency symbol.
- Contact: JSON-LD `telephone`, `wa.me` link and visible phone; phone and WhatsApp are rendered.
- Address: JSON-LD `address.streetAddress` and visible address text.
- Hours: JSON-LD `openingHours` and visible hours text.
- Language: `<html lang="...">` attribute.
- Intended links: `a[href]` values (anchors plus `https://wa.me/...` and `tel:...`).

Observed rendering note: spec contact fields `email` and `instagram` are not present in the rendered HTML (not in visible text, JSON-LD or links); only phone and WhatsApp are rendered. This is recorded as observed default-render behavior for the STAB-20 comparison.

## Baseline probe (measured offline)

Input spec: Sunrise Bakery, food, products Ragi bread 125 INR and Filter coffee 45.5 INR, hours 9 AM to 6 PM and Closed Sunday, phone +919876543210, WhatsApp 9876543210, address 12 Hill Rd, Pune, MH, 411001. Rendered for en, hi and mr.

- Rendered facts measured: language en/hi/mr; JSON-LD name "Sunrise Bakery", @type "FoodEstablishment", catalog [("Ragi bread", 125, "INR"), ("Filter coffee", 45.5, "INR")], hours, address "12 Hill Rd, Pune, MH, 411001", telephone "+919876543210", url "https://wa.me/9876543210"; links ["#products", "#hours", "#contact", "https://wa.me/9876543210", "tel:+919876543210"].
- Repair of broken HTML (missing lang attribute plus image without alt), all three locales: status REPAIRED, repaired_count 2, critical 0, repaired HTML present. Fact diff vs broken input: language filled (None to "en"). Stored path: new X-Storefront-Version header, original bundle unchanged, repaired bundle loads, exactly 1 repaired file added.
- Alt-only repair on intact-language HTML (en, hi, mr): status REPAIRED, repaired_count 1, fact diff empty, language preserved (en/hi/mr), alt attribute added.
- Fact-changing price candidate (125 to 999): REJECTED - status FAILED, repaired_count 0, no repaired HTML, no version header, 0 repaired files added.
- Fact-changing category candidate (FoodEstablishment to ElectronicsStore): REJECTED - status FAILED, repaired_count 0, no repaired HTML, no version header.
- Language-only candidate change (lang en to hi): ACCEPTED - status REPAIRED, repaired_count 2, version header present, repaired language "hi". The existing `_storefront_facts` comparison (visible text, links, JSON-LD metadata) does not compare the `<html lang>` attribute.
- Missing-language repair on hi/mr input: the deterministic `_fix_lang` fixer writes lang="en", so the repaired language differs from the rendered hi/mr language.

## Discrepancy reported to owner

For STAB-19/STAB-20 follow-up (Sarvesh and Dhiren): the two language observations above are reproducible with the offline probe (render en/hi/mr, inject an alt-only or language-only candidate, call the QA router with auto_repair). STAB-20 requires language to be compared before and after repair; the current fact comparison does not include it. No code change was made here because STAB-20 is blocked on STAB-19 and qa-service files are outside this step's scope.

## Handoff regression

- `python -m pytest services/nlp-service/tests -q` - exit 0, 72 passed in 1.54s.

## Failures, skips and limits

- Browser detection was stubbed because Playwright is not installed in this environment; no browser audit (STAB-18/STAB-19) result is claimed.
- No live service, live key or published bytes were involved.

## Next eligible task

Phase 6 independent preparation: check service health and explicit unavailable responses offline.

## Files changed

- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_5_EVIDENCE_2027-01-02.md`
