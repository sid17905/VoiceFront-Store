# Phase 2 - Sarvesh - Merchant Information Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `7139b24` (contains `5dbcf96`; `main` untouched)
- **Phase:** 2 - Merchant information
- **Assignment:** Check currency agreement in DOM and JSON-LD; review STAB-03..STAB-07 from the QA/repair/publishing perspective; trace facts through rendering/JSON-LD/publish.

## Measured Results

| Command | Result | Classification |
|---|---|---|
| `python -m pytest services/publish-service/tests -q -p no:cacheprovider` | `35 passed in 0.64s`; exit `0` | PASS |
| `python -m pytest tests/layout/test_jsonld.py -q -p no:cacheprovider` | `12 passed in 0.13s`; exit `0` | PASS |
| `python -m pytest services/layout-service/tests -q -p no:cacheprovider` | `11 passed in 3.43s`; exit `0` | PASS |
| Currency agreement check (5 categories x 5 currency/price cases) | `25` cases, `0` mismatches | PASS |

## Currency Agreement (DOM vs JSON-LD)

Independent check rendered every category (`food`, `apparel`, `electronics`, `pharmacy`, `services`) with `(INR, 1250)`, `(INR, 99.5)`, `(USD, 10)`, `(EUR, 7.25)` and `(INR, None)`:

- DOM `price_display` matched the expected formatted amount (`₹1,250`, `₹99.50`, `$10`, `€7.25`, `Ask for price`).
- JSON-LD `hasOfferCatalog.itemListElement[0].priceCurrency` and `.price` matched the input for all 25 cases.
- No currency mismatch between visible DOM and JSON-LD was observed.

### Finding P2-1 (STAB-03, owner Aayush)

For a product with `price=None`, the DOM renders `Ask for price` while `_render_json_ld` (`services/layout-service/core/renderer.py:379`) still emits an `Offer` with `"price": null`. This is not an invented amount, but it is an agreement/schema-validity gap between DOM and JSON-LD for price-on-request items.

## Verified Release Blocker: BUG-001 / BUG-002 / BUG-003 still reproduce

Re-running the `docs/v2/2027-01-01/TRACKING/PRICE_CHECKS.md` extraction recheck on `7139b24` (fallback, `GroqNotConfigured`) produced:

```text
[('Headphones', 3.0), ('Laptop', 54.0)] True []
[('Tea', 20.0), ('Coffee', 50.0), ('Tea for', 20.0), ('Coffee for', 50.0)] True []
[('Tea', 50.0), ('Coffee', 20.0)] True []
[('Tea', 20.0)] True []
[] True []
```

- **BUG-001 / BUG-002** remain: `Rs 3,499` is extracted as `3.0` and `Rs 54,990` as `54.0` in `_heuristic_fallback_extractor` (`services/nlp-service/core/schema_builder.py:158-168`), because the price regex `(\d+(?:\.\d+)?)` stops at the thousands comma. Grounding (`_check_model_facts`) is only applied to the Groq path, not the fallback.
- **BUG-003** remains: the fallback also emits extra items `Tea for` and `Coffee for`; the swapped (`Tea 50, Coffee 20`) and omitted (`Tea 20` only, empty catalog) model responses are accepted with `valid=True` and no structured issues.
- Because these wrong amounts propagate unchanged into rendered HTML, JSON-LD and the published artifact, this is a **P0 merchant-fact release blocker** under the stabilization plan (STAB-03, STAB-04, STAB-06). It is upstream of QA/publish; the publish gate faithfully publishes whatever audited spec it receives.

## Review of STAB-03..STAB-07 (QA / repair / publishing perspective)

- STAB-03 (price forms): currency agreement holds; BUG-001/002 wrong-amount extraction is unresolved.
- STAB-04 (product lists/associations): BUG-003 extra/duplicate items unresolved.
- STAB-05 (contact separation): not re-audited here; no contact-field defect observed in the QA/publish suites.
- STAB-06 (structured issues/correction): fallback returns `valid=True, issues=[]` for swapped/omitted/empty catalogs, so unresolved information is not surfaced as structured issues.
- STAB-07 (evaluation partitions): owned by Aayush; not independently re-scored here.

## Blockers

- P0: BUG-001/002/003 extraction defects (above) — owner Aayush.
- `B-003`, `B-006`, `B-014`, `B-016` remain as recorded.

## Next Eligible Task

Phase 3 (Speech and localization): review service availability and the missing-provider response, review STAB-08..STAB-11, and rerun the publish-service regression.
