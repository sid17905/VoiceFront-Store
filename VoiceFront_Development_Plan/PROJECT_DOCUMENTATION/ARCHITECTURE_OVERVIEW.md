# Architecture Overview

## System Purpose

VoiceFront Store converts a spoken or typed retail brief into a validated `StorefrontSpec`, renders a responsive storefront, audits it for critical accessibility/structural violations, optionally applies confirmed deterministic repairs and publishes a passing immutable version.

## Current Components

| Component | Path | Port | Responsibility |
|---|---|---:|---|
| Flutter client | `voicefront/` | n/a | Text/Android voice input, draft editing, layout/QA/publish calls, local history |
| ASR service | `services/asr-service/` | 8001 | Audio validation, Groq Whisper live transcription or explicit simulator |
| NLP service | `services/nlp-service/` | 8002 | Brief to validated `StorefrontSpec`; Groq plus deterministic fallback |
| Layout service | `services/layout-service/` | 8003 | Category templates or approved components to safe HTML; version storage; optional scrape |
| QA service | `services/qa-service/` | 8004 | Playwright/axe-core/custom detection, SORT ranking, deterministic repair, SQLite reuse |
| Publish service | `services/publish-service/` | 8005 | Fresh QA gate, S3 upload, CloudFront invalidation and live URL |

## Shared Packages and Data

- `packages/schemas/entity_types.py`: Pydantic source of truth for `StorefrontSpec`.
- `packages/common_utils/`: shared app factory, security/rate limiting, Groq client, validators and bundle storage.
- Generated layout bundles and repaired bundles live in configurable filesystem directories, normally under `.voicefront/bundles` or Compose volumes.
- QA history and verified repair patterns use SQLite through `QA_HISTORY_PATH`.

## End-to-End Flow

```text
Flutter text/Android WAV
  -> ASR /v1/asr/transcribe (optional for text)
  -> NLP /v1/nlp/extract
  -> Flutter draft review/edit
  -> Layout /v1/layout/generate -> stored version_id
  -> QA /v1/qa/run -> report; optional repaired version_id
  -> Flutter preview
  -> Publish /v1/publish -> fresh QA -> S3/CloudFront URL
```

## Security and Auth Boundaries

- `X-API-Key` protects `POST /v1/publish` and `POST /v1/layout/scrape` when `INTERNAL_API_KEY` is set. Missing or invalid keys return `401 UNAUTHORIZED`; `ENV=production` with an unset or blank key fails closed with `503 AUTH_NOT_CONFIGURED`.
- Development (`ENV=dev`) intentionally permits a missing key so local/offline flows work; production deployments must configure `INTERNAL_API_KEY` and explicit `ALLOWED_ORIGINS`.
- Per-route rate limits (60-second window; D-18 values) and request body caps apply to public routes. Body caps are enforced for declared `Content-Length` and for chunked bodies without `Content-Length`. Rate-limit state is per-process and in-memory, so effective limits multiply by the number of replicas; `X-Forwarded-For` must be sanitized by a trusted proxy before direct internet exposure.
- CORS defaults to explicit `http://localhost:3000,http://localhost:8080` origins with credentials disabled; `ALLOWED_ORIGINS` supplies an explicit comma-separated allow-list. A wildcard origin is not a default and must not be used in production.
- All caller-controlled HTML paths are escaped; JSON-LD escapes script termination; scrape URLs reject private/loopback targets.
- There is no end-user account authentication, role model, JWT/session layer or multi-tenancy in the current application; these remain deferred and must not be claimed as implemented.

## Current Implementation vs Deferred Abstract Features

**Implemented:** five services, Flutter text flow, Android recording, schema validation, Groq/fallback NLP, five localized templates, safe rendering, browser QA detection, deterministic repair, SQLite repair reuse, QA-gated publish, private S3/CloudFront Terraform.

**Partial or limited:** multilingual ASR/normalization, live audio evaluation, component-mode localization, browser E2E offline fixture behavior, live AWS proof, Flutter build proof on all platforms, repair coverage.

**Deferred or not implemented:** user accounts/multi-tenancy, server-side shop/version database, Postgres/Redis, Next.js/React Native clients, IndicLID/IndicXlit/IndicBERT, TF-IDF/kNN classifier, FAISS/CodeBERT, LLM repair, Google Maps embed, 50-rule expansion.

## Storage Ownership

- Flutter stores its local workspace in application documents as JSON.
- Layout writes generated HTML versions.
- QA reads generated versions and writes repaired versions plus SQLite history.
- Publish reads stored HTML and writes only under the published storefront prefix.
