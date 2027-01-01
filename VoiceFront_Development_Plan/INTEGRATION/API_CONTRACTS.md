# API Contracts

This file records the current public contracts. Fixed route paths and ports are invariants and must not be changed without a recorded decision.

## Common Conventions

- Base local endpoints use service ports: ASR `8001`, NLP `8002`, layout `8003`, QA `8004`, publish `8005`.
- JSON requests use UTF-8 and `Content-Type: application/json`.
- `X-Request-ID` is accepted or generated when absent/blank and returned on success and error responses, including middleware-generated 400/413/429/500 responses.
- Every error response uses the top-level shape `{ "error_code": "string", "message": "string" }`. `common_utils.service_app.create_app()` normalizes `HTTPException`, request-validation errors, domain errors, and unexpected failures; FastAPI `detail` wrappers are not part of the wire contract. Generic validation errors use `REQUEST_VALIDATION_ERROR`.
- Timestamps, when returned, are ISO 8601 UTC.
- `version_id` must be 1-64 characters, start with an ASCII letter or digit, and contain only ASCII letters, digits, underscores, or hyphens (`common_utils.validators.safe_version_id`). Invalid identifiers return 400 (`QA_INVALID_REQUEST` or `PUBLISH_INVALID_REQUEST`) before filesystem/S3 access; non-string values return 422 `REQUEST_VALIDATION_ERROR`.
- Operator-protected routes accept `X-API-Key` and fail closed in production when `INTERNAL_API_KEY` is unset.
- The Flutter client preserves HTTP status, `error_code`, and `message` from error envelopes and maps malformed/missing JSON fields to `502 INVALID_RESPONSE`; it never treats a simulator ASR response as live.

## 1. ASR — `POST /v1/asr/transcribe`

**Request:** `multipart/form-data`

| Field | Required | Notes |
|---|---|---|
| `audio_file` | Yes | Accepted audio formats; maximum 25 MB; MIME/extension and magic bytes validated |
| `shop_id` | No | Accepted for client compatibility and ignored. It is not forwarded to transcription, echoed, or persisted; Flutter does not send it. Removal or persistence requires D-13 sign-off. |
| `language` | No | Optional hint restricted to `en`, `hi`, and `mr`; locale tags such as `hi-IN` normalize to the base code. Unsupported hints return 400 `ASR_UNSUPPORTED_LANGUAGE`. |

**Flutter request shape:** `VoiceFrontBackendService.transcribe()` posts `multipart/form-data`
with field `audio_file`, filename `recording.wav`, MIME `audio/wav`, the normalized
`language` field, and `X-Request-ID`; the client timeout is 50 seconds. The live server
path waits up to 45 seconds for the upstream Groq call. The current client records WAV on
Android and rejects simulator/non-live responses as `503 ASR_SIMULATOR_MODE` /
`ASR_INVALID_RESPONSE`.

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

**Failure cases:** 400 invalid/unsupported audio or language; 413 too large; 422 malformed request; 429 rate limited; 502 transcription failed or upstream unavailable; 503 live upstream unavailable. `mode` is `live` or `simulator`; the simulator always includes a non-null warning.

## 2. NLP — `POST /v1/nlp/extract`

**Request:**

```json
{"prompt": "string", "transcript": "optional compatibility field", "language": "en", "shop_id": "optional"}
```

| Field | Required | Treatment |
|---|---|---|
| `prompt` | One of `prompt` / `transcript` | Direct text brief. |
| `transcript` | One of `prompt` / `transcript` | Backward-compatible alternative to `prompt`. Supplying both returns 400 `AMBIGUOUS_PROMPT`. |
| `language` | No | Optional language hint; missing or null defaults to `en`. |
| `shop_id` | No | Accepted for client compatibility and ignored; it is not used by extraction, echoed, or persisted. Flutter does not send it. Removal or persistence requires D-13 sign-off. |

Exactly one of `prompt` or `transcript` must contain non-blank text. Missing, null, empty, or whitespace-only input returns 400 `EMPTY_PROMPT`; over 4000 characters returns 422 `PROMPT_TOO_LONG`; malformed request fields return 422 `REQUEST_VALIDATION_ERROR`.

**Flutter flow:** after a live ASR transcript is returned, the client places it in the
prompt input; `_send()` then calls `extractStorefront()` with JSON
`{ prompt: <transcript>, language: en|hi|mr }` and `X-Request-ID`. The client does
not send `transcript` or `shop_id`. Non-200 envelopes preserve their status/code/message;
malformed `storefront_spec` or `invalid_fields` entries become `502 INVALID_RESPONSE`.

**Success 200:**

```json
{
  "storefront_spec": {"shop_name": "string", "category": "food", "products": []},
  "is_valid": true,
  "raw_prompt": "string",
  "invalid_fields": [{"field": "products", "reason": "confirm the catalog against the brief"}]
}
```

`StorefrontSpec`, `NlpExtractRequest`, and `NlpExtractResponse` are defined by `packages/schemas/entity_types.py`; the TypeScript mirror is generated from the same contract. `invalid_fields` is always a list of `{ "field": "string", "reason": "string" }` objects. Invalid extraction results use HTTP 200 with `is_valid: false` and at least one entry; they do not use an error envelope.

## 3. Layout — `POST /v1/layout/generate`

**Request:** JSON `StorefrontSpec`; optional `Accept-Language` (`en`, `hi`, `mr`). Unsupported locale values fall back to `en`.

**Success 200:**

```json
{"template_id": "food", "html": "<!doctype html>..."}
```

**Response headers:** `X-Storefront-Version: <uuid>`, `Content-Language`, `Vary: Accept-Language`.

**Failure cases:** 422 `LAYOUT_NO_TEMPLATE_MATCH` or `REQUEST_VALIDATION_ERROR`; 413 body too large; 429 rate limited; 500 `LAYOUT_RENDER_FAILED`.

## 4. Layout — `POST /v1/layout/scrape`

**Auth:** `X-API-Key` when configured.  
**Request:** `{ "url": "https://...", "selector": "css selector", "section_type": "nav" }`

**Success 200:** `ScrapeResult` containing `url`, `selector`, `found`, `screenshot_b64`, `bounding_box`, `css_path`, `computed_css`, `html_snippet`, `full_element_html`, `child_tags`, `text_preview`, `page_title`, `scraped_at`, `latency_ms`, `extracted_items`, and `status_code`.

**Failure cases:** 400 unsafe URL (`SCRAPER_URL_REJECTED`); 401 `UNAUTHORIZED`; 413 request too large; 422 `REQUEST_VALIDATION_ERROR`; 429 `RATE_LIMITED`; 500 `SCRAPER_FAILED`/`SCRAPER_BAD_OUTPUT`; 504 `SCRAPER_TIMEOUT`.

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

`status` is `PASSED`, `REPAIRED`, or `FAILED`. When a stored version is repaired and re-audited successfully, `X-Storefront-Version` identifies the stored repaired revision. `passed` means no critical violations.

**Failure cases:** 400 `QA_INVALID_REQUEST`; 404 `QA_VERSION_NOT_FOUND`; 413 request too large; 422 `REQUEST_VALIDATION_ERROR`; 429 `RATE_LIMITED`; 500 `QA_DETECT_PIPELINE_FAILURE` when browser detection cannot complete.

## 6. Publish — `POST /v1/publish`

**Auth:** `X-API-Key` when configured.  
**Request:** `{ "version_id": "uuid" }`

**Success 200:** `{ "live_url": "https://<domain>/storefronts/<version_id>/index.html", "published_at": "ISO-8601" }`

**Failures:** 400 `PUBLISH_INVALID_REQUEST`; 401 `UNAUTHORIZED`; 404 `PUBLISH_BUNDLE_NOT_FOUND`; 409 `PUBLISH_QA_NOT_PASSED`; 413 request too large; 422 `REQUEST_VALIDATION_ERROR`; 429 `RATE_LIMITED`; 502 `PUBLISH_QA_UNAVAILABLE` or `PUBLISH_S3_FAILED`; 503 `PUBLISH_QA_UNAVAILABLE` or `PUBLISH_NOT_CONFIGURED`.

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
