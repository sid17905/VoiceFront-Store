# VoiceFront-Store

A prompt-to-storefront pipeline: an English retail prompt is validated against a
shared Pydantic schema, rendered into a mobile-first storefront page, checked by a
real Playwright + axe-core accessibility audit, and published to a private S3 bucket
behind CloudFront.

## Architecture

Five independently deployable services:

| Service | Port | Responsibility |
|---|---|---|
| `asr-service` | 8001 | Audio transcription via Groq Whisper (`/v1/asr/transcribe`) |
| `nlp-service` | 8002 | Prompt → `StorefrontSpec` extraction (`/v1/nlp/extract`) |
| `layout-service` | 8003 | Spec → HTML storefront (`/v1/layout/generate`) |
| `qa-service` | 8004 | Browser-based accessibility audit + repair (`/v1/qa/run`) |
| `publish-service` | 8005 | Bundle validation, S3 upload, CloudFront invalidation (`/v1/publish`) |

All services share `packages/common_utils` (Groq client, service app factory,
security middleware, exceptions) and `packages/schemas` (Pydantic single source of
truth; JSON Schema and TypeScript are generated, never hand-edited).

## Storage and persistence

The current release does not run a server-side application database. Runtime data
is held in three local or artifact stores:

| Store | Location | Contents |
|---|---|---|
| Flutter local workspace | `voicefront-workspace.json` in the platform application-documents directory | Draft spec, page language, validation issues and local storefront versions; this is device-local state, not an account history |
| HTML bundles | `LAYOUT_BUNDLE_DIR` (default `.voicefront/bundles/generated`) and `QA_REPAIRED_BUNDLE_DIR` (default `.voicefront/bundles/repaired`) | Immutable generated and repaired HTML keyed by version ID; read-only seed bundles live in `data/seed/rendered_bundles` |
| QA history SQLite | `QA_HISTORY_PATH` (default `services/qa-service/qa_history.db`, or the Compose `qa-history` volume) | QA failure counts, verified repair signatures and reuse counts in `rule_failures`, `fix_store` and `verified_patches` |

Published HTML is uploaded to the configured S3 bucket at
`storefronts/{version_id}/index.html` and served through the configured CloudFront
distribution; no shop, account, version or publication database record is created.

Not implemented in this release: server-side shop or account persistence, Postgres,
Redis, user accounts, JWT/session authentication and multi-tenancy. The modules
`packages/common_utils/database.py`, `packages/common_utils/auth.py` and
`packages/common_utils/tenant.py` are unwired placeholders retained without deletion;
they must not be treated as active storage or auth (D-03, D-09).

Legacy design notes under `docs/procedure/` and `docs/v2/` may describe deferred
Postgres, Redis or FAISS designs; those documents are planning history, not current
runtime claims.

## Quickstart

```bash
# 1. Install shared packages (editable, no sys.path hacks)
pip install -e packages

# 2. Install service dependencies and run
pip install -r services/nlp-service/requirements.txt
python -m uvicorn services.nlp-service.main:app --port 8002
```

Set `GROQ_API_KEY` in `.env` (kept out of git). Without it every service falls back
to deterministic heuristics and reports `"mode": "fallback"` in `/health`.

## Known limitations

- **Multilingual voice** is out of scope; `language_detect` is a stub and Whisper's
  detected language is not yet used.
- **Repair learning** is a deterministic rule store, not FAISS/continual learning.
- **CloudFront custom domain** requires an ACM certificate in `us-east-1`; the
  default `*.cloudfront.net` URL is sufficient for a demo.
- **No end-user auth, multi-tenancy, or server-side shop/account database**; API-key
  auth protects the service, not accounts.
- **Repair cannot fix contrast or heading semantics** reliably; those remain
  `manual` in the QA report.
- **Load testing** is not included; the system is single-tenant.
