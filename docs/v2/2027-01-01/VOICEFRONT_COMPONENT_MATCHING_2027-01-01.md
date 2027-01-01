# VoiceFront | How reference websites become storefront components

[Plan index](README.md) · [Team assignments](MASTER_PHASE_PLAN.md)

**Reviewed 1 January 2027, Asia/Kolkata** · Revision `1690391` · [Audit handoff](VOICEFRONT_HANDOFF_2027-01-01.md) · [Stabilization plan](VOICEFRONT_STABILIZATION_2027-01-01.md)

## Short answer

VoiceFront currently has reference capture tools and an optional section assembler. **Normal generation selects a category template.** When component mode is enabled, the route chooses the first approved file per category and section in filename order. There is no quality comparison between sites, no compatibility ranking between sections and no automatic feedback from QA into selection.

**Recommendation** Keep the default templates. First build a reviewed pattern library and deterministic page comparison using the existing Playwright and Python stack. Introduce Scrapy with scrapy-playwright for scheduled multi-site collection if measurement shows a need. The immediate bottleneck in design variety is the conversion from source evidence to reusable patterns.

## 1. Current paths through the code

```mermaid
flowchart TD
    A[Merchant spec] --> B[Layout generate]
    B -->|Default| C[Category template]
    B -->|Component flag 1| D[First approved file in each section]
    D -->|All four available| E[Localized sandboxed Jinja sections]
    D -->|Missing section| C
    C --> F[Immutable bundle]
    E --> F
    F --> G[QA and verified repair]
    G --> H[Fresh publication audit]
    I[Operator URL and selector] --> J[Playwright scrape worker]
    J --> K[Inspection JSON]
    L[Curated offline sites] --> M[Playwright reference capture]
    M --> N[Offline decomposition to pending records]
    O[Scrapling fetch] --> P[Fixed section templates labeled approved]
    P --> Q[Local JSON library]
    N --> Q
    Q --> D
```

### A. Interactive inspection

The [layout app](../../../services/layout-service/main.py) registers [POST /v1/layout/scrape](../../../services/layout-service/routers/scrape.py) on port 8003. It accepts a URL, CSS selector and section type. It uses the operator-key dependency and URL validation. The current header is `X-API-Key` when configured. D-08 terminology remains to be reconciled.

1. The route starts [the Playwright worker](../../../services/layout-service/_playwright_worker.py) in a separate process with a 55-second outer timeout.
2. The worker opens headless Chromium at 1280 × 900. It tries network-idle navigation, then a load-based fallback.
3. It tries the requested selector, then ordered alternatives for navigation, hero, product grid or contact. The first match wins. Broad candidates such as a section or main can match the wrong visual region.
4. It records the matched selector, path, element bounds, selected computed styles, child tags, HTML, text preview, page title, timing and a highlighted viewport screenshot. It samples up to eight distinct short child text/link items. The route caps response fields.
5. The caller gets inspection JSON. The route does not promote a record into the library. The worker's reported 200/502 reflects its load flag. Treat it separately from a measured origin response status.

The Flutter generation flow has no call to this capture route in the inspected client. A merchant request does not require a live crawl. The layout Dockerfile installs Python dependencies but has no explicit Chromium installation step. Verify browser availability in the actual layout image before claiming containerized scraping. The QA image is a separate environment.

### B. Offline Playwright research

[Reference capture](../../../tools/scrape_design_reference.py) reads a curated site list, looks for four section types and captures rendered HTML, selected CSS properties, screenshots and provenance under `data/design-reference/<category>/<site>/`. The tracked reference directory at review contained two site-list files. A listed URL alone is not a capture record or evidence of permission.

[Decomposition](../../../tools/decompose_components.py) reads `sections.json` and emits **PENDING** records with captured HTML and CSS declarations. It currently writes `source_url=None` and does not carry forward the full provenance file. Keep this intermediate material out of live rendering until it is reviewed and rewritten into original components. A list of declarations also needs a valid scoped CSS rule before it can serve as a stylesheet.

### C. Offline Scrapling harvester

[Scrapling tool](../../../tools/scrape_with_scrapling.py) uses `Fetcher.get` and ordered CSS selectors. It saves a source snippet, then calls `adapt_to_jinja2`. For each supported section this function returns a fixed Jinja body. The source DOM does not determine that body's structure. It also assigns the same CSS declaration string and writes `APPROVED` with reviewer `scrapling-harvester`.

For example, the [food hero record](../../../data/component-library/hero/food-hero-zomato.json) contains a source heading in its provenance and a generic welcome block in its template. A different source name can point to exactly the same reusable design.

[REA enhanced scraper](../../../tools/rea_enhanced_scraper.py) returns a predefined example analysis. Do not count that result as live component discovery. The nested Scrapy checkout is not part of the normal generator and remains outside version control under D-16.

### D. Runtime selection and rendering

- [Classifier](../../../services/layout-service/core/template_classifier.py) returns `spec["category"]`. No TF-IDF, nearest-neighbor search or reference comparison runs here.
- [Generate route](../../../services/layout-service/routers/generate.py) uses the category palette, request locale and [Compose default](../../../infra/docker/docker-compose.dev.yml) of `LAYOUT_APPROVED_COMPONENTS=0`. It renders and stores a versioned bundle.
- With the flag set to `1`, [picker](../../../services/layout-service/core/component_picker.py) scans sorted JSON filenames for each section, checks category, review status and section type, then takes the first eligible variant. The helper exposes a random option but the route does not request it.
- [Renderer](../../../services/layout-service/core/renderer.py) applies locale, palette and merchant fields in an autoescaped Jinja sandbox in nav → hero → grid → contact order. Missing sections trigger the category fallback. The current assembly does not reconcile anchors, CSS conflicts or visual fit.
- Browser QA and SQLite repair reuse act on rendered pages. They do not learn which sections should be paired. The protected publish path re-audits the stored version.

## 2. Measured inventory and design quality

The following are offline measurements of repository data and in-memory renders. No external retailer was fetched. Exact strings are compared without normalization. Equal bodies identify duplication. Distinct bodies do not prove a visually different design.

| Section | APPROVED records | Distinct HTML bodies | Distinct HTML/CSS pairs | Harvester records |
|---|---:|---:|---:|---:|
| Navigation | 22 | 7 | 8 | 15 |
| Hero | 26 | 7 | 7 | 20 |
| Product grid | 19 | 7 | 7 | 13 |
| Contact | 17 | 7 | 7 | 11 |
| **All** | **84** | **28** | **29** | **59** |

- Of 84 records, 25 carry reviewer `system-seed` and 59 carry `scrapling-harvester`. Those 59 reduce to **four distinct HTML/CSS pairs**. Treat the review flag as a stored label, not proof of independent review.
- Only 25 of 84 passed Draft 7 validation against [the checked-in component schema](../../../packages/schemas/component_library.schema.json). All 59 failures supplied null for `provenance.source_screenshot` and `provenance.source_page_html`, where a supplied value must be a string. The picker does not run this schema check.
- The source evidence for `electronics-hero-amazon` and `food-hero-swiggy` contains “JavaScript is disabled”. These captures require review. This is a provenance issue, not a claim that these words appear on the rendered page.

### What the optional picker selects now

| Category | Nav | Hero | Grid | Contact |
|---|---|---|---|---|
| Food | food-nav-center | food-hero-httpbin | food-grid-cards | food-contact-card |
| Apparel | apparel-nav-elegant | apparel-hero-hm | apparel-grid-minimal | apparel-contact-hm |
| Electronics | electronics-nav-flipkart | electronics-hero-amazon | electronics-grid-compact | electronics-contact-flipkart |
| Pharmacy | pharmacy-nav-clean | pharmacy-hero-1mg | pharmacy-grid-badges | pharmacy-contact-apollo247 |
| Services | services-nav-housing | services-hero-housing | services-grid-rates | services-contact-booking |

The food example illustrates the problem. A filename pointing to HTTPBin can win over a food-specific design because it sorts first. Changing merchant catalog length within the same category will not change this choice.

### Two-mode comparison

Used the existing [layout matrix fixture](../../../services/layout-service/tests/test_layout_matrix.py) with five categories × three languages × two modes. Checked rendered DOM with BeautifulSoup. These are static link and metadata checks. They measure neither visual quality nor browser accessibility.

| Outcome | Default templates | First approved sections |
|---|---:|---:|
| Pages rendered | 15 | 15 |
| Pages with a description meta element | 15 | 0 |
| Pages linking to missing `#hours` | 0 | 15 |
| Pages linking to missing `#products` | 0 | 3 |
| Pages with any unresolved local fragment | 0 | 15 |

The three extra missing product anchors were services pages. Use an anchor contract between sections. A nav requiring `#products` cannot be paired with a grid providing only `#services`. A merchant with no hours should have no link to an absent hours section.

### Reproduce from the repository root

Run the following as Python in the existing test environment with `jsonschema` and BeautifulSoup available. Both checks are read-only. This captures the reported counts, invalid property paths and chosen IDs.

```python
from collections import Counter
from pathlib import Path
from runpy import run_path
import json
import sys
from bs4 import BeautifulSoup
from jsonschema import Draft7Validator

sys.path.insert(0, 'packages')
matrix = run_path('services/layout-service/tests/test_layout_matrix.py')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

rows = [read(p) for p in sorted(Path('data/component-library').glob('*/*.json'))]
approved = [r for r in rows if r['review_status'] == 'APPROVED']
validator = Draft7Validator(read(Path('packages/schemas/component_library.schema.json')))
print('records, approved, valid', len(rows), len(approved), sum(map(validator.is_valid, rows)))
print(Counter('.'.join(map(str, err.path)) for r in rows for err in validator.iter_errors(r)))
print('reviewers', Counter(r.get('reviewed_by') for r in approved))
print('review captures', [r.get('variant_id') for r in rows if 'javascript is disabled' in str(r).lower()])
def counts(batch):
    return len(batch), len({r['html'] for r in batch}), len({(r['html'], r['css']) for r in batch})
print('records, HTML, HTML/CSS', counts(approved))
print('harvester', counts([r for r in approved if r.get('reviewed_by') == 'scrapling-harvester']))
for section in matrix['SECTIONS']:
    batch = [r for r in approved if r['section_type'] == section]
    print(section, counts(batch), Counter(r.get('reviewed_by') for r in batch))

for category in matrix['CATEGORIES']:
    spec = dict(matrix['BASE_SPEC'], category=category)
    palette = matrix['get_palette'](category)
    chosen = matrix['pick_components'](spec)
    print(category, [v['variant_id'] for v in chosen.values()])
    for lang in matrix['LOCALES']:
        pages = {
            'default': matrix['render'](category, spec, palette, locale=lang),
            'sections': matrix['render_components'](spec, palette, chosen, locale=lang),
        }
        for mode, html in pages.items():
            dom = BeautifulSoup(html, 'html.parser')
            missing = [a['href'] for a in dom.select('a[href^="#"]') if not dom.find(id=a['href'][1:])]
            print(category, lang, mode, bool(dom.select_one('meta[name=description]')), missing)
```

## 3. Recommended GitHub stack

Public upstream repositories were checked using `git ls-remote --symref` on 1 January 2027. This verifies repository references. No package versions, compatibility, licenses or speed were benchmarked by that check. Review versions, dependency policy and licenses before adoption.

| Project | Recommended role | Decision for VoiceFront |
|---|---|---|
| [Playwright Python](https://github.com/microsoft/playwright-python) | Render JavaScript, inspect actual computed layout, record viewport evidence and validate results | **Keep now.** Existing browser tooling already supplies the expensive visual information. |
| [Scrapling](https://github.com/D4Vinci/Scrapling) | Current static HTML acquisition and CSS selection | Keep for the first benchmark if useful. Replace the fixed-body adapter and automatic approval before running another harvest into release data. |
| [Scrapy](https://github.com/scrapy/scrapy) | Repeatable offline jobs, crawl scheduling, per-host throttling, duplicate requests, caching and export | **Preferred batch crawler** once repeat collections need orchestration. Use a packaged dependency for the offline tool. Do not commit the nested clone. |
| [scrapy-playwright](https://github.com/scrapy-plugins/scrapy-playwright) | Browser rendering on selected Scrapy requests | Use on JS-dependent or layout-sensitive pages. Prove browser/host compatibility before committing to the batch runner. |
| [selectolax](https://github.com/rushter/selectolax) | Parse saved HTML and identify repeated element structures with its Lexbor backend | **Preferred processor to benchmark** against existing BeautifulSoup for offline batches. DOM parsing alone cannot measure actual geometry. |
| [tinycss2](https://github.com/Kozea/tinycss2) | Parse stylesheet rules and declarations for structured inspection | Optional when CSS syntax matters. Use browser-computed styles for cascade, responsive changes and geometry. |

Start with existing Playwright, BeautifulSoup and Python dictionaries or dataclasses. Compare a second implementation using Scrapy, selective Playwright and selectolax on the same inputs. Add tinycss2 only if stylesheet analysis improves the feature set. Do not install two independent crawl frameworks into the request path. Avoid a new service, vector database, heavy model or LLM call per element. Existing D-09 and I-A7 apply.

## 4. Proposed component workflow

**Design principle** Use permitted references to learn patterns and visual relationships. Build original, reusable Jinja components populated only with merchant facts. Never route captured third-party HTML, scripts, trackers, copy, brand assets or customer information into a published merchant page.

### Offline collection and processing

1. **Source register.** Start with owned, licensed or explicitly permitted public examples. Track source, category, permitted use, review owner, crawl limits, robots policy, capture time, retention and reason for inclusion. Respect site restrictions. Skip denied, login-only and unusable pages.
2. **Acquire once.** Prefer cached or conditional HTTP retrieval for stable content. Reuse snapshots for repeated parsing. Escalate to a browser for dynamic content or viewport geometry. Bound per-site requests, total pages and browser concurrency. Retain provenance separately from publishable data.
3. **Reject unusable evidence.** Detect empty app shells, disabled-JavaScript notices, consent walls, unrelated regions, missing dimensions and placeholders. Flag uncertain captures for review. A successful load alone is insufficient.
4. **Identify multiple candidates.** Use landmarks, heading hierarchy, repeated sibling structure, product/price patterns, link density and bounding boxes. Compare candidate regions within each section role. Record the reason a region was classified as a catalog, hero, nav or contact.
5. **Describe patterns.** Record mobile and desktop columns, wrapping, text density, card structure, spacing scale, heading order, contrast, image ratio, CTA position, optional content, anchors required/provided, supported languages and item-count suitability. Separate observed source attributes from validated properties of the original template.
6. **Deduplicate.** Compare exact bodies first. Then normalize whitespace, merchant-specific text and nonsemantic names for structural comparison. Preserve important link targets, semantics and bindings. Cluster similar DOM shapes and visual layouts for review. Keep all source evidence linked to the canonical pattern.
7. **Author and review.** Write original localized, scoped templates using shared design tokens, merchant field bindings and guarded optional sections. New candidates stay PENDING. Require human or CI approval per D-06 and record the reviewer and evidence. Validate schema, keyboard behavior, layout and merchant-fact preservation.
8. **Build a read-only catalog.** Prepare a versioned index offline by category, role, compatibility and measured quality. Cache the parsed index per revision with predictable invalidation. Keep the live data directories read-only under I-A8.

### Runtime matching

Choose a coherent page, not four independently attractive fragments.

1. Read only the validated spec, requested locale and approved catalog revision. Derive available merchant fields, catalog size, name length, currency, image availability and preferred contact channel if explicitly supplied.
2. Exclude unapproved, unsupported, invalid or stale candidates. Reject combinations requiring missing fields, conflicting IDs, broken anchors, unsupported locale labels, incorrect price behavior or unverified facts.
3. Score remaining candidates using observed mobile usability, fit to catalog and available fields, accessibility, locale behavior, visual consistency and page cost. Keep the reasons for each decision. Establish weights only after a baseline and human review.
4. Shortlist several candidates per role. A trial of three per role gives at most 3⁴ = 81 combinations before pruning. This is a proposed search bound, not measured performance. Filter incompatible pairs before rendering. Score shared typography, spacing, color tokens, heading order and CTA consistency across the full page.
5. Prefer a deterministic ordering with stable variant IDs as the final tie-break. Precompute expensive browser checks offline. Render the best valid choice, or the existing category template if no combination qualifies. Keep the independent QA and publishing gates unchanged.
6. Store selection evidence for evaluation through an approved diagnostic mechanism. Record catalog revision, template IDs, reasons, fallback, validation outcome and latency without publishing source provenance or secrets. Preserve API shapes and the existing UUID lifecycle.

### Worked example

A Marathi bakery provides 16 priced items, no product photos, a WhatsApp number and no opening hours.

| Role | Preferred design | Reason to reject an alternative |
|---|---|---|
| Navigation | Compact links to menu and contact | An hours link would be broken. |
| Hero | Text-led Marathi introduction with the supplied CTA | A photo-dependent banner requires absent assets. |
| Catalog | Compact text menu with clear rupee prices | A large image grid wastes space and obscures the price list. |
| Contact | Localized WhatsApp action using the supplied number | A map or additional phone number lacks source data. |

An electronics shop with product imagery and specifications could use a different grid even if its preferred heading style is similar. Keep the existing category boundary unless a cross-category policy is approved. Compare patterns across reference sites within eligible roles. Do not combine merchant facts across businesses.

## 5. Dependency-ordered implementation proposal

Keep this optional work behind a separate activation decision. The [historical Phase B proposal](../../procedure/PHASE_B_COMPONENT_LIBRARY_PROPOSAL.md) requires team agreement for expanded live assembly. This design retains the local catalog. It does not assume approval to change storage or public contracts.

| ID | Owner | Depends on | Output and proof |
|---|---|---|---|
| CMP-01 | Siddhesh | STAB-02 | Record scope, source permissions, review authority, allowed files and proof registration. Reproduce the inventory above. |
| CMP-02 | Dhiren + Siddhesh | CMP-01 | Resolve review/schema conflicts below. Demonstrate that invalid, unreviewed and duplicate candidates cannot enter selection. Preserve historical evidence. |
| CMP-03 | Dhiren | CMP-02 | Capture permitted fixtures offline. Prove repeatability, cache hits, browser fallback and rejection of unusable snapshots. |
| CMP-04 | Dhiren | CMP-03 | Label candidate regions, measure responsive structure and compare to reviewer annotations. Report precision and recall per role. |
| CMP-05 | Dhiren + Sarvesh | CMP-04 | Deduplicate and author distinct patterns. Validate locale, anchor and optional-data contracts and reviewer provenance. |
| CMP-06 | Dhiren | CMP-05, STAB-07 | Build deterministic combination selection. Test conflicting anchors, tied scores, missing metadata, no valid combination and default fallback. |
| CMP-07 | Sarvesh | CMP-06, STAB-21 | Compare default, first-approved and ranked pages on identical merchant fixtures. Repeat QA, fact preservation, mobile and performance checks. |
| CMP-08 | Siddhesh and team | CMP-07, usability evidence | Review whether merchant outcomes improved. Keep disabled if evidence is inconclusive. After approval, repeat affected release checks and demonstrate rollback to the default setting. |

### Decisions needed before changing the library

- D-06 requires PENDING on harvest and permits approval only by human or CI review. The current Scrapling tool labels its own results APPROVED. Stop using that output as proof of review.
- The current schema accepts PENDING, APPROVED and REJECTED. D-06 also names DUPLICATE. Decide how to record duplicate relationships before changing status values. Decide how unavailable screenshot and HTML references should be represented. Never invent asset paths.
- The existing inventory test explicitly requires exactly 84 files and every file APPROVED. Directly reclassifying current records or mixing pending candidates into that directory would conflict with I-T1. Preserve the assertion and existing corpus. Propose a separate pending area and approved release manifest, with an owner-reviewed migration and additional tests before any cutover.
- The agent contract lists L3 for deduplication, but the verifier list lacks L3 and its file scope does not cover every harvester or schema change. Resolve scope and proof registration before implementation. No decision is silently overridden here.

## 6. How to show the new approach is better

**Collector benchmark** Use the same permitted static and dynamic pages, saved fixtures, viewport set, hardware and network policy. Compare current capture, cached static-first capture and selective Playwright. Record cold and warm time, requests, browser launches, bytes, peak memory, failures, usable reviewed patterns per page and reviewer minutes per accepted pattern. Compare parsers on identical saved HTML. Faster parsing alone may have little effect on browser-dominated work.

**Design benchmark** Compare A, default category templates, B, existing first-approved assembly, and C, proposed ranked assembly, on the same holdout specs. Keep merchant facts, locale and viewport fixed. Run the stabilization matrix, then blind the design labels and randomize order for merchant tasks. Avoid reusing tuning examples as evaluation evidence.

| Outcome | Measurement |
|---|---|
| Correctness | Full catalog and contact equality, accurate currency and JSON-LD, no invented merchant facts |
| Compatibility | Broken target count, duplicate IDs, empty actions, overflow and missing metadata |
| Accessibility | Critical findings, other findings by rule, keyboard, focus, screen reader and zoom results |
| Merchant utility | Correctly find an item, price or contact action, completion time, mistakes and stated preference |
| Runtime cost | Candidate count, fallback rate, generation median/p95, page size and browser measurements |
| Genuine variation | Distinct approved structures and visual patterns, with reviewer-confirmed usefulness |

**Activation rule proposed for review** Reject candidates that change merchant facts, introduce critical findings or break required navigation. Show measurable benefit on agreed merchant tasks without unacceptable regressions in accessibility, reliability or cost. Agree thresholds after collecting a baseline under D-04. If the new design does not improve the outcomes, retain the existing category templates and use the findings to improve the library.
