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

With `price=None`, the DOM reads `Ask for price` and the offer contains `"price": null`. No amount was fabricated. Confirm the desired structured-data treatment separately before making a schema-validity claim.

## Extraction defects on `7139b24`

Run the [offline extraction recheck](../../docs/v2/2027-01-01/TRACKING/PRICE_CHECKS.md) at this revision. The first two rows force `GroqNotConfigured`. The last three supply mocked completion responses.

```text
[('Headphones', 3.0), ('Laptop', 54.0)] True []
[('Tea', 20.0), ('Coffee', 50.0), ('Tea for', 20.0), ('Coffee for', 50.0)] True []
[('Tea', 50.0), ('Coffee', 20.0)] True []
[('Tea', 20.0)] True []
[] True []
```

- **BUG-001 (P0)** · Fallback stopped at the grouping commas and returned 3 and 54 for Headphones and Laptop. The expected prices were 3,499 and 54,990.
- **BUG-002 (P1)** · Fallback added `Tea for` and `Coffee for` to the two correctly named products.
- **BUG-003 (P0)** · Mocked model responses swapped the prices, omitted Coffee or dropped the entire catalog. All three were accepted without a structured issue.

The first two errors appeared in rendered HTML and JSON-LD. This recheck did not upload those examples. Passing QA alone cannot confirm that an extracted catalog matches the brief.

## Review of STAB-03..STAB-07 (QA / repair / publishing perspective)

- STAB-03 requires correct grouped amounts, including the BUG-001 example.
- STAB-04 requires exactly the named items and associations, including the BUG-002 case.
- STAB-05 contact separation was outside this recheck.
- STAB-06 requires correction or structured issues for BUG-003.
- Siddhesh owns STAB-07. Sarvesh did not independently rescore the evaluation partitions.

## Blockers

- The [defect register](../../docs/v2/2027-01-01/VOICEFRONT_HANDOFF_2027-01-01.md#defect-register-and-reproduction) assigns these extraction issues to Aayush. Siddhesh has the Phase 0 correction handoff.
- `B-003`, `B-006`, `B-014`, `B-016` remain as recorded.

## Handoff

Repeat the named-pair checks and follow the results through rendering, QA and stubbed delivery. [Phase 2](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-2) still requires accepted STAB-06 evidence before scoring.
