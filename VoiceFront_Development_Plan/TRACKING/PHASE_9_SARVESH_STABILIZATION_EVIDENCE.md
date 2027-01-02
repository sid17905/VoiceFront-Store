# Phase 9 - Sarvesh - Pattern Library Evidence

- **Date:** 2027-01-02
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Candidate revision:** `c4d6f74` (contains `5dbcf96`; `main` untouched)
- **Phase:** 9 - Pattern library
- **Assignments:** `CMP-05` (shared with Dhiren; requires `CMP-04`) and `INT-02` (requires `INT-01`, `CMP-02`).

## Dependency Status

- No `CMP-01`, `CMP-02`, `CMP-03`, `CMP-04`, or `INT-01` evidence exists in `VoiceFront_Development_Plan/TRACKING/` (only `SAR-*`, `SID-*`, `DHI-*` and phase evidence files are present). Neither `docs/v2/2027-01-01/TRACKING/PROGRESS_TRACKER.md` nor `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md` records these IDs.
- `CMP-05` and `INT-02` are proposed IDs; neither is registered in `scripts/verify_step.py --list`. There is no registered proof to run for either.
- **CMP-05 and INT-02 remain blocked.** CMP-05 requires CMP-04 and must wait for INT-04 before final acceptance. INT-02 requires INT-01 and CMP-02. See the [dependency order](../../docs/v2/2027-01-01/INTEGRATION/DEPENDENCY_TRACKER.md#phase-9).

## CMP-05 - Independent Review (Deduplication, Contracts, Provenance)

### Inventory and duplication

Siddhesh checked the inventory on `8263aa0`. Read the JSON files one section below `data/component-library`, count exact `html` strings and `(html, css)` pairs, then group by `reviewed_by` and inspect the two provenance source fields. This reproduced the following body and pair counts, 59 harvester records and 59 pairs of null source fields.

- 84 APPROVED records reduce to **28 distinct HTML bodies** and **29 distinct HTML/CSS pairs**; **56 records are extra HTML copies**.
- Duplicate HTML groups: `contact` 11 files, `hero` 20 files, `nav` 15 files, `nav` (`food-center.json`, `food-classic.json`) 2 files, `product_grid` 13 files.
- Per category-section distinct HTML / total: `nav` food 2/3, apparel 2/4, electronics 2/4, pharmacy 2/4, services 2/7; `hero` food 3/5, apparel 2/4, electronics 2/5, pharmacy 2/6, services 2/6; `product_grid` food 3/3, apparel 2/2, electronics 2/4, pharmacy 2/5, services 2/5; `contact` food 3/3, apparel 2/3, electronics 2/2, pharmacy 2/3, services 2/6.
- The [picker](../../services/layout-service/core/component_picker.py) filters on category, approval label and section, then uses first or random selection. Dhiren leads region labeling in CMP-04. Dhiren and Sarvesh share deduplication and pattern creation in CMP-05.
- First-approved selection observed: food `food-nav-center/food-hero-httpbin/food-grid-cards/food-contact-card`; apparel `apparel-nav-elegant/apparel-hero-hm/apparel-grid-minimal/apparel-contact-hm`; electronics `electronics-nav-flipkart/electronics-hero-amazon/electronics-grid-compact/electronics-contact-flipkart`; pharmacy `pharmacy-nav-clean/pharmacy-hero-1mg/pharmacy-grid-badges/pharmacy-contact-apollo247`; services `services-nav-housing/services-hero-housing/services-grid-rates/services-contact-booking`.

### Reviewer provenance

- All 84 records are labelled `review_status: APPROVED`, but `reviewed_by` is only `scrapling-harvester` (59) or `system-seed` (25). There is no human reviewer identity and no independent review evidence.
- `tools/scrape_with_scrapling.py` (lines 152-168) auto-assigns `review_status: "APPROVED"` and `reviewed_by: "scrapling-harvester"` from a fixed section adapter; the source DOM does not determine the body. The picker never validates `reviewed_by` or `provenance`.
- 84/84 records carry a `provenance` object, but 59 records have `provenance.source_screenshot: null` and `provenance.source_page_html: null`. `packages/schemas/component_library.schema.json` declares both as `"type": "string"`, so those 59 records are schema-invalid; the picker does not run schema validation (`jsonschema` is not installed in `.venv`, so this was verified by direct field/type inspection rather than a validator run).

### Locale contract

- 0/84 records declare a `locale` or `language` field. Locale is applied at render time only: `services/layout-service/core/renderer.py:_localize_component_template` (line 158) substitutes known English strings using `_COMPONENT_LOCALE_STRINGS` for `hi`/`mr`; `_SUPPORTED_LOCALES = {"en", "hi", "mr"}` (line 46). There is no per-component locale contract or validation.
- `test_localized_component_pages_declare_locale_and_labels` (`services/layout-service/tests/test_components.py`) checks `html lang`, `Hours`/`Contact`/WhatsApp labels and English-label absence for the selected components only.

### Anchor contract

- Raw library anchors (before render-time adaptation): `id` targets - contact 17, products 18, services 1; nav `href="#..."` links - products 21, contact 22, hours 22, services 1. Contact components do not carry `id="hours"`; the renderer injects it when hours exist (`renderer.py:_component_fields`, lines 489-500).
- The renderer adapts anchors at render time (`_component_fields`, lines 480-503): rewrites nav `href="#products"` and grid `id="products"` to the catalog anchor (`products` or `services`), and strips nav links to absent `products`/`hours`/`contact`.
- Before adaptation, the reported numbers of incompatible raw nav and grid pairs were food 0/9, apparel 0/8, electronics 0/16, pharmacy 0/20 and services 10/35. For example, `services-nav-housing` refers to `#products` while `services-grid-rates` supplies `#services`. Check rendered anchors separately.

### Optional-data contract

- In-memory render of every variant with a minimal spec (no contact/hours/products/description/location) and a full spec, in `en`/`hi`/`mr`: **504 renders, 0 failures, 0 `None` leaks**. Optional-data handling is therefore verified at render time through `_component_fields` and Jinja guards, not through a per-component schema/contract.

### CMP-05 checks run

| Command | Result |
|---|---|
| `.venv\Scripts\python.exe -m pytest services/layout-service/tests/test_layout_matrix.py services/layout-service/tests/test_components.py -q` | `7 passed in 1.06s` |
| `.venv\Scripts\python.exe -m pytest services/publish-service/tests -q` (Phase 9 handoff regression) | `35 passed in 0.65s` |

## INT-02 - Independent Review (Batching, Limits, Cache, Browser Pool)

- No batch endpoint exists: `services/layout-service/routers/generate.py` exposes only a synchronous `POST /v1/layout/generate` (`def generate_layout`, line 38) and `services/layout-service/routers/scrape.py` exposes only a single-URL `POST /v1/layout/scrape` (`async def scrape_element`, line 90).
- Repository search for `cache`, `etag`, `if-none-match`, `content-hash`, `LRU`, `ttl`, `semaphore`, `threadpool`, `concurrent.futures` across `services/layout-service`, `services/qa-service` and `services/publish-service` returned no matching implementation (only Docker `pip --no-cache-dir` and CloudFront invalidation references). There is no conditional cache refresh and no unchanged-vs-modified source check.
- No per-site limits or bounded concurrency: `scrape_element` runs one subprocess per request via `asyncio.to_thread(subprocess.run, ...)` with a 55 s timeout; `services/layout-service/_playwright_worker.py` launches a fresh Chromium (`p.chromium.launch(headless=True)`) per invocation. There is no browser pool, and the pool-only-for-dynamic-pages rule is not applicable because no batch/pool exists.
- `INT-02` is therefore **NOT IMPLEMENTED** in this tree and remains **BLOCKED** on `INT-01` and `CMP-02`.

## Blockers

- Missing prerequisite evidence: `CMP-01`..`CMP-04`, `INT-01`; downstream `INT-02` also needs `CMP-02`.
- No distinct-pattern authoring or deduplication (28 distinct HTML bodies from 84 records); no human reviewer provenance; 59 schema-invalid provenance records; no locale/anchor/optional-data contracts enforced at selection time.
- No batching, per-site limits, conditional cache refresh or browser pool for `INT-02`.

## Handoff

The [Phase 10 sample](PHASE_10_SARVESH_STABILIZATION_EVIDENCE.md) compares two existing render modes. CMP-07 still needs CMP-06, STAB-21 and a completed INT-08 comparison. INT-08 needs INT-06, INT-07 and STAB-21. Phase 5 observations alone leave STAB-21 open.
