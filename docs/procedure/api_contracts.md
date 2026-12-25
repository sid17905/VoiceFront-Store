# VoiceStorefront — API Contracts

Versioned request/response shapes for every endpoint named in `flow.md`. Naming follows
`common_references.md` exactly — `snake_case` JSON fields, enum values in `UPPER_CASE`.
Treat this file as the schema source for hand-written contracts; `packages/schemas` is the
machine-readable mirror generated from these (or vice versa — pick one direction and don't
let them diverge; recommendation: hand-edit here, generate JSON Schema + Pydantic + TS from it).

API version prefix: `/v1/...` on every route below (omitted in `flow.md` for brevity).

---

## POST /v1/asr/transcribe
**Service:** asr-service

Request (`multipart/form-data`):
```json
{
  "audio_file": "<binary, wav/mp3/ogg>",
  "shop_id": "accepted for compatibility; ignored and not persisted",
  "language": "optional hint: en | hi | mr"
}
```

Optional fields: `language` is an optional hint restricted to `en`, `hi`, or `mr`; locale tags normalize to the base code and unsupported hints return 400 `ASR_UNSUPPORTED_LANGUAGE`. `shop_id` is accepted for client compatibility but ignored: it is not forwarded to transcription, echoed, or persisted. Flutter does not send `shop_id`. Removing it or persisting it requires D-13 sign-off.

Response `200`:
```json
{
  "transcript": "string",
  "language": "hi | en | mr",
  "confidence": 0.0,
  "segments": [
    { "start_sec": 0.0, "end_sec": 4.2, "text": "string" }
  ],
  "mode": "live | simulator",
  "warning": "string | null"
}
```

Errors use the shared envelope and include 400 invalid audio/language, 413 oversized upload, 422 malformed request, 429 rate limited, 502 transcription failure, and 503 unavailable live upstream.
```json
{ "error_code": "string", "message": "string" }
```

---

## POST /v1/nlp/extract
**Service:** nlp-service

Request:
```json
{
  "prompt": "string (or provide transcript instead)",
  "transcript": "optional backward-compatible alternative",
  "language": "en | hi | mr (optional; defaults to en)",
  "shop_id": "accepted for compatibility; ignored and not persisted"
}
```

Exactly one of `prompt` or `transcript` must contain non-blank text. Supplying both returns 400 `AMBIGUOUS_PROMPT`; missing, empty, or whitespace-only input returns 400 `EMPTY_PROMPT`; input over 4000 characters returns 422 `PROMPT_TOO_LONG`; malformed request fields return 422 `REQUEST_VALIDATION_ERROR`. `shop_id` is ignored, not echoed, and not persisted; Flutter does not send it. Removing it or persisting it requires D-13 sign-off.

Response `200`:
```json
{
  "storefront_spec": { "shop_name": "string", "category": "food", "products": [] },
  "is_valid": true,
  "raw_prompt": "string",
  "invalid_fields": [ { "field": "products", "reason": "confirm the catalog against the brief" } ]
}
```

Invalid extraction results still return HTTP 200 with `is_valid: false` and a non-empty `invalid_fields` list. Each entry is exactly `{ "field": "string", "reason": "string" }`. Malformed request fields return 422 `REQUEST_VALIDATION_ERROR`; empty or ambiguous input uses the 400 errors documented above.

---

## POST /v1/layout/generate

Send a StorefrontSpec object directly. Use Accept-Language with en, hi, or mr. English is the default. A successful response has JSON fields template_id and html. Content-Language identifies the selected locale. X-Storefront-Version identifies the immutable HTML artifact.

## POST /v1/qa/run

Send version_id for a generated or repaired artifact, or html for a direct audit. Auto-repair is off by default. A successful response includes qa_report, status, and repaired_html. The report includes violation counts, repair notes, and passed. Pass uses the no-critical rule. When a repair of a stored artifact is verified, X-Storefront-Version identifies the repaired artifact and repaired_html contains that version. An unavailable browser produces an error response.

## POST /v1/publish

Send {"version_id":"<version ID>"} and X-API-Key when the stage uses an operator key. Publish reads one immutable artifact and requires a fresh server-side QA pass on those bytes before uploading. Success returns live_url and published_at. The URL is https://{domain}/storefronts/{version_id}/index.html. An unknown version returns 404, failed QA returns 409, and an unavailable QA service blocks upload with an upstream or configuration error.

## Cross-cutting conventions for every endpoint
- All timestamps: ISO 8601, UTC.
- Generated version IDs are UUIDv4. Caller-supplied `version_id` values must be 1-64 ASCII letters, digits, underscores, or hyphens, starting alphanumeric; invalid values return 400 (`QA_INVALID_REQUEST` or `PUBLISH_INVALID_REQUEST`) before filesystem/S3 access, while non-string values return 422 `REQUEST_VALIDATION_ERROR`.
- All error bodies share the shape `{ "error_code": "string", "message": "string" }` — the frontend has exactly one error-parsing function (`parseApiError()` in `packages/api-client`), not one per service.
- NLP `invalid_fields` is always a list of `{ "field": "string", "reason": "string" }` objects. Invalid extraction results return HTTP 200 with `is_valid: false` and at least one entry.
- Pagination (only relevant to `storefronts/page.tsx` listing published sites): `?limit=&cursor=`, not offset-based.
