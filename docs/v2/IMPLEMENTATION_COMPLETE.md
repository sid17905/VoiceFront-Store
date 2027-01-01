# VoiceFront-Store V2: Reconciled Implementation Status

**1 January 2027** — [Team plan and quick links](2027-01-01/README.md) · [Current audit and session handoff](2027-01-01/VOICEFRONT_HANDOFF_2027-01-01.md) · [Dependency-ordered stabilization plan](2027-01-01/VOICEFRONT_STABILIZATION_2027-01-01.md) · [Website capture and component matching](2027-01-01/VOICEFRONT_COMPONENT_MATCHING_2027-01-01.md)

Reconciled on 2026-12-31 as part of `SID-08`. Earlier versions of this file claimed
`100% Functional` and `PRODUCTION-READY`; those claims were stale and overstated the
current evidence. This file summarizes the implemented baseline and points to measured
evidence instead of presenting targets as results.

## Current Baseline

| Area | Implemented and verified | Evidence / limitation |
|---|---|---|
| Service topology | Five FastAPI services on fixed ports/routes: ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005 | `docs/INVARIANTS.md` I-A1-I-A3; `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md` |
| Shared contracts | Pydantic `StorefrontSpec` is the schema source of truth; generated JSON Schema/TypeScript drift check passes | `python scripts/check_invariants.py --rule schema-drift` |
| ASR | Audio validation; live Groq Whisper path or explicit simulator mode; simulator output is rejected by the Flutter client as live transcription | ASR tests and `voicefront/test/backend_contract_test.dart`; live WER is not measured |
| NLP | Prompt/transcript to validated `StorefrontSpec`; Groq path with deterministic fallback; structured `invalid_fields` | NLP tests and schema-F1 integration test; live quality remains unmeasured without approved keys/clips |
| Layout | Five localized category templates; safe escaping; JSON-LD; fallback page; immutable version storage; approved-component mode is explicit-only | Layout invariant tests and layout matrix evidence |
| QA and repair | Playwright/axe-core plus custom checks; 19 active rules (10 axe-core, 9 custom); deterministic repair with SQLite reuse | QA suite and browser E2E evidence; default managed Chromium is unavailable locally (`B-003`), documented Chrome channel works |
| Publish | Fresh server-side QA gate; fail-closed on failed/unavailable QA; S3 upload; CloudFront invalidation confirmation | Publish and browser E2E tests use stubbed AWS; live S3/CloudFront is blocked by `B-006` |
| Flutter client | Text flow, draft editing, layout/QA/preview/publish, Android WAV recording path, explicit permission/error notices, operator-key prompt on `401` with one retry | `flutter analyze --no-pub` clean; Flutter tests pass; Android build/device proof is not available on every platform |
| Security | `X-API-Key` on publish/scrape when configured; production fails closed with `503 AUTH_NOT_CONFIGURED`; rate limits, body caps, CORS allow-list, path traversal and SSRF guards | Security suite and `TRACKING/SID-05_SECURITY_EVIDENCE.md`; process-local limiter limitation recorded as `B-015` |
| Infrastructure | Compose configuration validates; five services and hardened Dockerfiles are present; Terraform source exists | Docker daemon/runtime unavailable locally (`B-014`); Terraform `apply` is human-only (D-05) |

## Operator Key Workflow

- `VoiceFrontBackendService.publish()` attaches `X-API-Key` only when a non-empty key is supplied.
- A non-empty key is refused over plaintext HTTP unless `API_HOST` is `localhost`, `127.0.0.1`, or the Android emulator alias `10.0.2.2`; the refusal is `403 INSECURE_API_HOST`.
- `ChatScreen._publish()` prompts once on `401 UNAUTHORIZED`, stores the key only in the in-memory `_operatorKey` field, retries once, and reports an error if the retry still fails.
- `_save()` never writes the key to `voicefront-workspace.json`, and the client does not log the key.
- Publish-service enforcement is in `packages/common_utils/security.py::require_api_key`; production with an unset or blank `INTERNAL_API_KEY` returns `503 AUTH_NOT_CONFIGURED`.

## Partial, Limited, or Environment-Blocked

- Live Groq audio/text benchmarks, WER, and non-English voice quality require licensed clips and approved keys.
- Live S3/CloudFront publication has not run; all publish proofs are stubbed-AWS proofs (`B-006`).
- Local Docker build/start/runtime proof is unavailable because the daemon is absent; Compose config validation passes (`B-014`).
- Playwright's managed Chromium build is not installed locally; the documented system Chrome channel is the working local path (`B-003`).
- Android device/emulator microphone and platform build proof is environment-dependent; host-side Flutter tests cover contract and error behavior.
- Component-mode rendering remains explicit-only because its meta-description/section-anchor parity is incomplete.
- The rate limiter is per-process and trusts the first `X-Forwarded-For` value until ingress is configured (`B-015`).

## Not Implemented (Deferred)

User accounts, roles, JWT/session authentication, multi-tenancy, server-side shop/version
database, Postgres/Redis, Next.js/React Native clients, IndicLID/IndicXlit/IndicBERT,
TF-IDF/kNN classification, FAISS/CodeBERT, LLM repair, Google Maps embed, and the
50-rule expansion remain deferred. Legacy notes under `docs/procedure/` and older
`docs/v2/` files are planning history, not runtime claims.

## Corrections to Superseded Claims

| Earlier claim | Current evidence |
|---|---|
| `4/4 services complete` | Five services exist and are the fixed topology. |
| `22/22 tests passing` | Test counts are recorded per suite in `docs/results.md` and evidence files; they are not a frozen total. |
| `Publish stubbed / needs boto3` | Publish is implemented and QA-gated; live AWS remains unverified and stubbed in tests. |
| `PRODUCTION-READY` | Local/demo-ready with explicit blockers and deferred scope; production readiness is not claimed. |
| `Flutter 5 screens, full UI` | Current client has chat, draft, and webview screens; orphan screens were not retained. |
| `QA 18 rules` | The current active inventory is 19 rules (10 axe-core + 9 custom). |
| `Next.js / React Native clients` | Flutter is the active client; empty web scaffolding is not a delivered frontend. |
| `REA integration ready` | REA is optional tooling and is not part of the runtime release path. |
