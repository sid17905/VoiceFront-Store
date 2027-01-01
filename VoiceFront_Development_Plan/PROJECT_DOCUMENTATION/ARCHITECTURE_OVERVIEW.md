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
- Generated and repaired HTML bundles are immutable filesystem artifacts in `LAYOUT_BUNDLE_DIR` and `QA_REPAIRED_BUNDLE_DIR` (defaults `.voicefront/bundles/generated` and `.voicefront/bundles/repaired`, or Compose named volumes). Read-only seed bundles remain under `data/seed/rendered_bundles`.
- QA history and verified repair patterns use a stdlib `sqlite3` file at `QA_HISTORY_PATH`, containing `rule_failures`, `fix_store` and `verified_patches`. This is QA optimization state only, not a shop, account or application database.
- `packages/common_utils/database.py`, `auth.py` and `tenant.py` are unwired placeholders with no runtime imports in any service, package, test or script. SQLAlchemy, `python-jose` and `passlib` are not declared dependencies. The files are retained without deletion until an owner approves removal or a persistence/auth scope change.
- No server-side shop or account database, Postgres, Redis, user accounts, JWT/session authentication or multi-tenancy is implemented (D-03, D-09).
- Legacy design notes under `docs/procedure/` and `docs/v2/` may describe deferred Postgres, Redis or FAISS designs; they are planning history, not current implementation claims.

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
- Flutter sends `X-API-Key` only for publish after the operator enters it in response to a `401`. The key is held in memory for the session, is never written to `voicefront-workspace.json` or logs, and is refused over plaintext HTTP unless `API_HOST` is `localhost`, `127.0.0.1`, or the Android emulator alias `10.0.2.2` (error `403 INSECURE_API_HOST`).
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

- Flutter stores one device-local workspace as `voicefront-workspace.json` in the application-documents directory: draft, page language, validation issues and local versions. It is not synchronized to a server or user account.
- Layout writes immutable generated HTML versions to `LAYOUT_BUNDLE_DIR`.
- QA reads generated, repaired and seed bundles in that order, writes immutable repaired versions to `QA_REPAIRED_BUNDLE_DIR`, and writes optimization-only SQLite state to `QA_HISTORY_PATH`. That SQLite file is not an application, shop or account database.
- Publish reads stored HTML and uploads bytes to S3 under `storefronts/{version_id}/index.html`; it creates no database record.

## ASR and NLP Implementation Notes (Aayush, AAY-03 to AAY-12)

- ASR service (`services/asr-service`): accepts multipart `audio_file` plus optional `language`; normalizes approved en/hi/mr aliases; labels simulator responses with `mode` and a synthetic warning only when `ASR_MODE=simulator` is explicitly set; live mode fails closed with 503 `ASR_UPSTREAM_UNAVAILABLE` and never returns a canned transcript; enforces the 25 MB cap after read with 413 `ASR_FILE_TOO_LARGE`; uses a 25 s upstream call timeout and 45 s server transcription timeout (Flutter client timeout 50 s); transcript normalization handles Unicode digits and currency words only when attached to numbers. IndicLID/IndicXlit remain deferred and are not claimed as implemented.
- NLP service (`services/nlp-service`): accepts exactly one of `prompt` or `transcript`, returns structured `invalid_fields` as `{field, reason}`, and uses only the shared Groq client. Model output is schema-validated, retried once for corrections, and checked against brief facts; malformed output, grounding failures, upstream failures and explicit timeouts fall back with a labelled `llm` reason. Deterministic fallback extraction supports English, Hindi and Marathi briefs, with service-category disambiguation before apparel keywords. Server timeout is 25 s and Flutter client timeout is 30 s.
- Evaluation (`scripts/evaluate_multilingual.py`, `scripts/benchmark_voice_pipeline.py`, `scripts/measure_voice_latency.py`): supports reproducible offline fallback runs and reports mode/sample counts; audio WER and live Groq measurements require licensed clips plus credentials and are explicitly reported as blocked when absent.
