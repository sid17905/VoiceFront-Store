# API Contracts

This file records the current public contracts. Fixed route paths and ports are invariants and must not be changed without a recorded decision.

## Common Conventions

- Base local endpoints use service ports: ASR `8001`, NLP `8002`, layout `8003`, QA `8004`, publish `8005`.
- JSON requests use UTF-8 and `Content-Type: application/json`.
- `X-Request-ID` is accepted or generated and returned on responses.
- Errors should use `{ "error_code": "string", "message": "string" }`; FastAPI `detail` wrappers remain visible where current code uses them and must be normalized only by an approved contract change.
- Timestamps, when returned, are ISO 8601 UTC.
- `version_id` values must pass shared safe-version validation before filesystem/S3 use.
- Operator-protected routes accept `X-API-Key` and fail closed in production when `INTERNAL_API_KEY` is unset.

## 1. ASR — `POST /v1/asr/transcribe`

**Request:** `multipart/form-data`

| Field | Required | Notes |
|---|---|---|
| `audio_file` | Yes | Accepted audio formats; maximum 25 MB; MIME/extension and magic bytes validated |
| `shop_id` | No | Currently accepted but not persisted; SID-03 must document final treatment |
| `language` | No | Optional language hint; detected language returned in response |

**Success 200:**

```json
{
  "transcript": "string",
  "language": "en",
  "confidence": 0.0,
  "segments": [],
  "mode": "live",
  "warning": null
}
```

**Failure cases:** 400 invalid/unsupported audio; 413 too large; 503 live upstream unavailable; 502 transcription failed; 429 rate limited.

## 2. NLP — `POST /v1/nlp/extract`

**Request:**

```json
{"prompt": "string", "transcript": "optional compatibility field", "language": "en", "shop_id": "optional"}
```

Exactly one of `prompt` or `transcript` supplies the brief. Empty/whitespace input returns 400; over 4000 characters returns 422.

**Success 200:**

```json
{
  "storefront_spec": {"shop_name": "string", "category": "food", "products": []},
  "is_valid": true,
  "raw_prompt": "string",
  "invalid_fields": [{"field": "products", "reason": "confirm the catalog against the brief"}]
}
```

`StorefrontSpec` is defined by `packages/schemas/entity_types.py`.

## 3. Layout — `POST /v1/layout/generate`

**Request:** JSON `StorefrontSpec`; optional `Accept-Language` (`en`, `hi`, `mr`).

**Success 200:**

```json
{"template_id": "food", "html": "<!doctype html>..."}
```

**Response headers:** `X-Storefront-Version: <uuid>`, `Content-Language`, `Vary: Accept-Language`.

**Failure cases:** 422 no template match or invalid spec; 500 render/storage failure.

## 4. Layout — `POST /v1/layout/scrape`

**Auth:** `X-API-Key` when configured.  
**Request:** `{ "url": "https://...", "selector": "css selector", "section_type": "nav" }`

**Success 200:** scrape result containing URL, selector, found flag, screenshot, bounding box, CSS/provenance, snippets, extracted items and timings.  
**Failure cases:** 400 unsafe URL; 504 scrape timeout; 500 scraper failure; 401 unauthorized; 429 rate limited.

## 5. QA — `POST /v1/qa/run`

**Request:** `{ "version_id": "uuid", "html": null, "auto_repair": false }` or direct HTML for isolated tests. At least one source is required.

**Success 200:**

```json
{
  "qa_report": {
    "passed": true,
    "pass_rule": "no-critical",
    "total_violations": 0,
    "critical_violations": 0,
    "repaired_count": 0,
    "avg_repair_latency_ms": null,
    "violations": [],
    "repair_notes": [],
    "elapsed_ms": 12.3
  },
  "status": "PASSED",
  "repaired_html": null
}
```

When a stored version is repaired and re-audited successfully, `X-Storefront-Version` identifies the stored repaired revision. `passed` means no critical violations.

## 6. Publish — `POST /v1/publish`

**Auth:** `X-API-Key` when configured.  
**Request:** `{ "version_id": "uuid" }`

**Success 200:** `{ "live_url": "https://<domain>/storefronts/<version_id>/index.html", "published_at": "ISO-8601" }`

**Failures:** 400 invalid request; 401 unauthorized; 404 bundle not found; 409 QA not passed; 502 QA unavailable/invalid; 503 QA or publish configuration unavailable.

Publish must call QA on the exact loaded HTML before upload. A failed, unavailable or inconsistent QA result must prevent S3 upload.

## Rate Limits and Body Caps

| Route | Limit/minute | Body cap |
|---|---:|---:|
| `/v1/asr/transcribe` | 10 | 25 MB |
| `/v1/nlp/extract` | 30 | 64 KB |
| `/v1/layout/generate` | 60 | 512 KB |
| `/v1/layout/scrape` | 5 | 8 KB |
| `/v1/qa/run` | 10 | 2 MB |
| `/v1/publish` | 5 | 8 KB |
