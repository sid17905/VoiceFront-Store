# DHI-04 Layout Matrix and Component-Mode Decision

**Date:** 2026-12-28  
**Owner:** Dhiren  
**Task:** `DHI-04` - Component-mode decision and full layout matrix  
**Dependency:** `DHI-03` (completed)  
**Status:** COMPLETED

## Scope

Validated both supported layout paths:

- Monolithic category templates through `render()`
- Approved component assembly through `render_components()` and `pick_components()`

The matrix covers all five categories (`food`, `apparel`, `electronics`, `pharmacy`, `services`) and all three supported locales (`en`, `hi`, `mr`).

## Matrix Result

Command used from `services/layout-service`:

```text
python -m pytest tests/test_layout_matrix.py -q
```

The automated matrix passed all 15 category/locale combinations in both rendering modes (`30` page renders total).

For every rendered page, the matrix verified:

- `<html lang="...">` matches the requested supported locale
- Localized contact and hours labels are present
- Product name and price are present
- WhatsApp link is present
- JSON-LD appears exactly once, parses as JSON, and contains the expected schema type, shop name, WhatsApp URL, and opening hours
- Viewport metadata is present
- Component-mode output differs from the monolithic output

## Component Inventory

All `84` component-library files are `APPROVED`. Every category has approved variants for all four required sections.

| Section | food | apparel | electronics | pharmacy | services | Total |
|---|---:|---:|---:|---:|---:|---:|
| `nav` | 3 | 4 | 4 | 4 | 7 | 22 |
| `hero` | 5 | 4 | 5 | 6 | 6 | 26 |
| `product_grid` | 3 | 2 | 4 | 5 | 5 | 19 |
| `contact` | 3 | 3 | 2 | 3 | 6 | 17 |
| **Total** | **14** | **13** | **15** | **18** | **24** | **84** |

## Localization Audit

An all-variant audit rendered every approved variant in `hi` and `mr` and inspected visible text nodes and `aria-label` attributes. The audit found one remaining English component string (`In-store Pickup & Delivery`) and it was added to the in-memory component translation map. After the fix, the only remaining ASCII text in the audited pages is merchant-supplied test content.

## Mode Parity Findings

Component mode renders successfully, but it is not yet at parity with the monolithic path:

- Component pages do not include the monolithic `<meta name="description">` metadata.
- Selected component contact sections link navigation to `#hours` without emitting a matching `id="hours"` anchor.
- The selected `services` component navigation links to `#products`, while its product grid uses `id="services"`.
- Component output is intentionally shorter/different from the monolithic output because it assembles individual approved variants rather than the full category template.

## Decision

**Keep `LAYOUT_APPROVED_COMPONENTS` at `0` as the Compose default.**

`infra/docker/docker-compose.dev.yml` already defaults the flag to `0`; no configuration change is required. Component mode remains available for explicit matrix/QA testing with `LAYOUT_APPROVED_COMPONENTS=1`, but should not become the default until metadata and anchor parity are closed and QA re-validates both modes.

## Handoff

- Compose default remains monolithic (`LAYOUT_APPROVED_COMPONENTS=0`).
- Sarvesh can exercise both modes in QA by setting `LAYOUT_APPROVED_COMPONENTS=1` explicitly for component-mode cases.
- `DHI-04` acceptance criteria are satisfied: 15/15 category/locale combinations render, all four sections have approved variants for every category, and the deployment-mode decision is recorded in `CHANGE_LOG.md`.
