# VoiceFront Store Environment Reference

Updated 2026-12-31 (`SID-09`) to match the runtime code and
`infra/docker/docker-compose.dev.yml`. Real `.env` files are git-ignored; never copy
secret values into tracked documentation or examples.

## Global Service Settings

| Variable | Default | Runtime behavior |
|---|---|---|
| `ENV` | `dev` | `production` disables `/docs` and makes protected routes fail closed if `INTERNAL_API_KEY` is unset or blank (`503 AUTH_NOT_CONFIGURED`). Other values behave as development. |
| `LOG_LEVEL` | `INFO` | Root logger level (`DEBUG`, `INFO`, `WARNING`, `ERROR`). |
| `ALLOWED_ORIGINS` | `http://localhost:3000,http://localhost:8080` | Comma-separated CORS allow-list. Do not use a wildcard in production. |
| `GROQ_API_KEY` | empty | Shared Groq credential. Empty, `mock`, `placeholder`, and `your_groq_api_key_here` are treated as unconfigured. |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | Shared chat/extraction model. |
| `GROQ_REPAIR_MODEL` | `llama-3.1-8b-instant` | Optional repair-model override in the shared Groq client; current deterministic repair does not require an LLM call. |
| `GROQ_ASR_MODEL` | `whisper-large-v3` | ASR transcription model. |
| `INTERNAL_API_KEY` | empty | When set, `X-API-Key` is required for publish and scrape. Required in production. |

## Artifact and Bundle Paths

| Variable | Default | Used by |
|---|---|---|
| `LAYOUT_BUNDLE_DIR` | `.voicefront/bundles/generated` | Layout writes immutable generated HTML; QA and publish read it. Compose uses `/app/runtime/generated`. |
| `QA_REPAIRED_BUNDLE_DIR` | `.voicefront/bundles/repaired` | QA writes immutable repaired HTML; publish reads it. Compose uses `/app/runtime/repaired`. |
| `QA_HISTORY_PATH` | `services/qa-service/qa_history.db` | Stdlib SQLite QA history and verified-patch reuse. Compose uses `/app/runtime/qa/history.db`. |

## ASR (port 8001)

| Variable | Default | Runtime behavior |
|---|---|---|
| `ASR_MODE` | `live` | `live` calls Groq Whisper and fails closed with `503 ASR_UPSTREAM_UNAVAILABLE` when unavailable. `simulator` is explicit and returns `mode: simulator` plus a warning; the Flutter client rejects simulator output as live. |
| `DEFAULT_ASR_LANGUAGE` | `hi` | Used only by the optional `core/multilingual_asr.py` stub; not used by the active live transcription path. |

Audio uploads must use a supported extension/MIME pair and audio magic bytes. Maximum
size is 25 MB. Language hints are restricted to `en`, `hi`, and `mr`; locale tags such as
`hi-IN` normalize to the base code.

## NLP (port 8002)

NLP uses the shared `GROQ_API_KEY` and `GROQ_MODEL`. Without a usable key it returns an
explicit deterministic fallback result; it does not fabricate a live-mode claim.

## Layout (port 8003)

| Variable | Default | Runtime behavior |
|---|---|---|
| `LAYOUT_TEMPLATE_DIR` | empty | Empty/whitespace falls back to the repository templates directory. |
| `LAYOUT_BUNDLE_DIR` | `.voicefront/bundles/generated` | Immutable generated HTML output. |
| `LAYOUT_APPROVED_COMPONENTS` | `0` | `1` enables approved-component mode explicitly. The default stays monolithic because component-mode meta/section-anchor parity is incomplete. |
| `INTERNAL_API_KEY` | empty | Protects `/v1/layout/scrape` when set; fail-closed in production. |

The template directory is read-only at runtime. Do not write generated files into
`data/constraint-rules/` or `data/component-library/`.

## QA (port 8004)

| Variable | Default | Runtime behavior |
|---|---|---|
| `LAYOUT_BUNDLE_DIR` | `.voicefront/bundles/generated` | Generated bundle input. |
| `QA_REPAIRED_BUNDLE_DIR` | `.voicefront/bundles/repaired` | Repaired bundle output. |
| `QA_HISTORY_PATH` | `services/qa-service/qa_history.db` | SQLite history/verified-patch store. |
| `QA_CHROMIUM_CHANNEL` | unset | Optional Playwright channel name. Local proof uses `chrome` when the managed Chromium build is absent (`B-003`). |
| `QA_AXE_CORE_PATH` | service-local `node_modules/axe-core/axe.min.js` | Optional explicit axe-core JS path. |
| `GROQ_API_KEY` | empty | Present in the shared env contract; deterministic repair/reuse does not depend on a live model. |

Viewport widths are fixed in code at `320, 375, 768, 1024, 1440`. QA history is
optimization state only; it is not an application database.

## Publish (port 8005)

| Variable | Default | Runtime behavior |
|---|---|---|
| `QA_URL` | unset | Required base URL for the fresh server-side QA gate. Missing returns `503 PUBLISH_QA_UNAVAILABLE`. Compose uses `http://qa-service:8004`. |
| `INTERNAL_API_KEY` | empty | Protects `/v1/publish` when set; production fails closed if unset/blank. |
| `PUBLISH_DOMAIN` | empty | CloudFront hostname used in the published URL; validated before upload. |
| `PUBLISH_S3_BUCKET` | empty | Target bucket. Bucket and distribution ID are required before upload. |
| `PUBLISH_CLOUDFRONT_DIST_ID` | empty | Distribution to invalidate and poll. |
| `PUBLISH_AWS_REGION` | `ap-south-1` | AWS region; validated before upload. |
| `LAYOUT_BUNDLE_DIR` | `.voicefront/bundles/generated` | Generated bundle input. |
| `QA_REPAIRED_BUNDLE_DIR` | `.voicefront/bundles/repaired` | Repaired bundle input. |

AWS credentials come from the normal AWS credential chain (environment, profile, or
instance role), never from tracked files. Live S3/CloudFront remains human-approved and
stubbed in automated proofs (`B-006`).

## Flutter Client

Compile-time values supplied with `--dart-define`:

| Define | Default | Behavior |
|---|---|---|
| `API_HOST` | `10.0.2.2` | Android emulator alias for the host. Use the deployed HTTPS host outside local/emulator testing. |
| `API_SCHEME` | `http` | Publish refuses to attach a non-empty `X-API-Key` over non-HTTPS unless the host is `localhost`, `127.0.0.1`, or `10.0.2.2` (`403 INSECURE_API_HOST`). |

The client normalizes language to `en`, `hi`, or `mr`. The operator key is kept only in
memory for the session and is never written to `voicefront-workspace.json` or logs.

## Deferred or Inactive Settings

Legacy documents and some `.env.example` files still mention Postgres, Redis, FAISS,
IndicBERT, Next.js, Google Maps, `QA_VIEWPORT_WIDTHS`, `QA_GROQ_MODEL`,
`QA_FAISS_INDEX_PATH`, `QA_SIMILARITY_THRESHOLD`, and `DATABASE_URL`. These are not
active runtime dependencies of the current release.

- `DATABASE_URL` appears only in the unwired `packages/common_utils/database.py` placeholder.
- `REDIS_URL`, `QA_FAISS_INDEX_PATH`, and `QA_SIMILARITY_THRESHOLD` are not read by any runtime service.
- Current QA uses stdlib SQLite at `QA_HISTORY_PATH`, fixed viewports in code, and the shared Groq client.
- Current client scope is Flutter; Next.js and Google Maps remain deferred.
