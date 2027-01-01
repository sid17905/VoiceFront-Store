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

- `X-API-Key` protects publish and scrape when `INTERNAL_API_KEY` is set; production fails closed if missing.
- Fixed-window rate limits and request body caps apply to public routes.
- All caller-controlled HTML paths are escaped; JSON-LD escapes script termination; scrape URLs reject private/loopback targets.
- There is no end-user account authentication, role model or multi-tenancy in the current application.

## Current Implementation vs Deferred Abstract Features

**Implemented:** five services, Flutter text flow, Android recording, schema validation, Groq/fallback NLP, five localized templates, safe rendering, browser QA detection, deterministic repair, SQLite repair reuse, QA-gated publish, private S3/CloudFront Terraform.

**Partial or limited:** multilingual ASR/normalization, live audio evaluation, component-mode localization, browser E2E offline fixture behavior, live AWS proof, Flutter build proof on all platforms, repair coverage.

**Deferred or not implemented:** user accounts/multi-tenancy, server-side shop/version database, Postgres/Redis, Next.js/React Native clients, IndicLID/IndicXlit/IndicBERT, TF-IDF/kNN classifier, FAISS/CodeBERT, LLM repair, Google Maps embed, 50-rule expansion.

## Storage Ownership

- Flutter stores its local workspace in application documents as JSON.
- Layout writes generated HTML versions.
- QA reads generated versions and writes repaired versions plus SQLite history.
- Publish reads stored HTML and writes only under the published storefront prefix.


## ASR and NLP Implementation Notes (Aayush, AAY-03 to AAY-12)

- ASR service (`services/asr-service`): accepts multipart `audio_file` plus optional `language`; normalizes approved en/hi/mr aliases; labels simulator responses with `mode` and a synthetic warning only when `ASR_MODE=simulator` is explicitly set; live mode fails closed with 503 `ASR_UPSTREAM_UNAVAILABLE` and never returns a canned transcript; enforces the 25 MB cap after read with 413 `ASR_FILE_TOO_LARGE`; uses a 25 s upstream call timeout and 45 s server transcription timeout (Flutter client timeout 50 s); transcript normalization handles Unicode digits and currency words only when attached to numbers. IndicLID/IndicXlit remain deferred and are not claimed as implemented.
- NLP service (`services/nlp-service`): accepts exactly one of `prompt` or `transcript`, returns structured `invalid_fields` as `{field, reason}`, and uses only the shared Groq client. Model output is schema-validated, retried once for corrections, and checked against brief facts; malformed output, grounding failures, upstream failures and explicit timeouts fall back with a labelled `llm` reason. Deterministic fallback extraction supports English, Hindi and Marathi briefs, with service-category disambiguation before apparel keywords. Server timeout is 25 s and Flutter client timeout is 30 s.
- Evaluation (`scripts/evaluate_multilingual.py`, `scripts/benchmark_voice_pipeline.py`, `scripts/measure_voice_latency.py`): supports reproducible offline fallback runs and reports mode/sample counts; audio WER and live Groq measurements require licensed clips plus credentials and are explicitly reported as blocked when absent.
