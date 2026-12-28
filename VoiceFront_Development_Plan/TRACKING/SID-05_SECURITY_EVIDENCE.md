# SID-05 Security Verification Evidence

- **Date measured:** 2026-12-28
- **Planned task date:** 2026-12-29
- **Owner:** Siddhesh
- **Task:** `SID-05`
- **Module:** M08 Security
- **Scope:** API-key protection for publish and scrape, development/production behavior, rate limits, request body caps, CORS defaults, and secret handling without inventing end-user authentication.
- **Result:** PASS for all acceptance criteria. Residual operational limitations are recorded in `B-015`; the `D-08` header-name mismatch is recorded as a decision needed.

## Acceptance Criteria

| Criterion | Result | Evidence |
|---|---|---|
| Protected routes accept valid keys and reject invalid keys | PASS | `services/publish-service/routers/publish.py` and `services/layout-service/routers/scrape.py` depend on `require_api_key()`. Missing and invalid keys return `401 UNAUTHORIZED`; valid keys reach the route handler (publish returns `404 PUBLISH_BUNDLE_NOT_FOUND`, scrape returns `400 SCRAPER_URL_REJECTED`). Covered by `tests/security/test_route_auth.py`, including the focused publish/scrape unauthorized test. |
| Production misconfiguration fails closed | PASS | With `ENV=production` and `INTERNAL_API_KEY` unset or blank, both routes return `503 AUTH_NOT_CONFIGURED`. The scrape route's `ImportError` fallback also returns `503 AUTH_NOT_CONFIGURED` instead of allowing access. Covered by `test_production_without_internal_api_key_fails_closed` and `test_blank_key_required_in_production`. |
| No user-auth claim is made | PASS | `ARCHITECTURE_OVERVIEW.md` states that end-user account authentication, roles, JWT/session handling and multi-tenancy are not implemented and remain deferred. No user-auth or multi-tenancy code was added. |

## Verified Behavior

- **API-key dependency:** `require_api_key()` reads `INTERNAL_API_KEY` from the environment. A configured key is compared to `X-API-Key` using constant-time `hmac.compare_digest` on UTF-8 bytes; missing, invalid and non-ASCII keys return `401 UNAUTHORIZED`. The response body contains only the shared error envelope, never the key.
- **Development and production:** `ENV=dev` with no key permits the route intentionally for local/offline work. `ENV=production` with no key or a whitespace-only key returns `503 AUTH_NOT_CONFIGURED`. A configured key is enforced in both environments.
- **Publish and scrape scope:** `publish.py` keeps its router-level dependency; `scrape.py` keeps its route-level dependency and now fails closed when the shared security module is unavailable. No fixed route path, port or request/response contract was changed.
- **Body caps:** `SecurityMiddleware` is now a pure ASGI middleware. It rejects declared `Content-Length` values over the cap with `413 REQUEST_TOO_LARGE`, rejects malformed or negative `Content-Length` with `400 INVALID_CONTENT_LENGTH`, and buffers/caps chunked bodies that omit `Content-Length`, replaying valid chunked bodies to the downstream handler.
- **Rate limits:** configured routes return `429 RATE_LIMITED` with `Retry-After` after the configured window limit, while `/health` is not limited or capped.
- **CORS:** the shared app factory defaults to explicit `http://localhost:3000,http://localhost:8080` origins with `allow_credentials=False`; unknown origins are not reflected. `ALLOWED_ORIGINS` can supply an explicit comma-separated list. A wildcard is not a default and must not be configured for production.
- **Configuration wiring:** `infra/docker/docker-compose.dev.yml` passes `INTERNAL_API_KEY` to both `layout-service` and `publish-service`; the layout and publish `.env.example` files document blank key placeholders. No secret value was added to a tracked file.

### Configured Defaults

| Route | Rate limit (per 60 seconds) | Body cap |
|---|---:|---:|
| `/v1/asr/transcribe` | 10 | 25 MiB |
| `/v1/nlp/extract` | 30 | 64 KiB |
| `/v1/layout/generate` | 60 | 512 KiB |
| `/v1/layout/scrape` | 5 | 8 KiB |
| `/v1/qa/run` | 10 | 2 MiB |
| `/v1/publish` | 5 | 8 KiB |

These values are the D-18 defaults in `packages/common_utils/security.py`.

## Required Failure-Mode Probes

| Failure mode | Result | Evidence / residual risk |
|---|---|---|
| Development mode permits missing key | PASS (intentional) | `test_key_optional_in_dev` and `test_development_without_key_remains_available` confirm that `ENV=dev` with no key reaches the route, while production fails closed. |
| Rate limiter is process-local | CONFIRMED LIMITATION (`B-015`) | `RateLimiter._hits` is an in-memory per-process dictionary; with N replicas the effective limit is N times the configured values. `_client_ip()` also trusts the first `X-Forwarded-For` value, so ingress must sanitize that header behind a trusted proxy. No acceptance blocker for the current single-process verification. |
| A test secret leaks into logs | PASS | `test_api_key_does_not_leak_into_logs_or_responses` captures root logs and response bodies for invalid and valid publish requests and asserts the test key is absent. Auth failure and success responses are checked for the key as well. |
| CORS origins are too broad | PASS (default); configuration guard required | `test_default_cors_does_not_reflect_unknown_origin` and `test_configured_cors_allows_only_explicit_origins` pass. Operators must keep `ALLOWED_ORIGINS` explicit and must not set `*` in production. |

## Commands and Measured Results

All commands were run from `F:\VoiceFront-Store` with the repository Python environment.

| Command | Result |
|---|---|
| `python -m pytest tests/security -q` | `73 passed in 1.83s`; exit 0 |
| `python -m pytest tests/security/test_route_auth.py -q -k reject_missing_and_invalid_keys` | `2 passed, 9 deselected in 1.27s`; exit 0 |
| `python -m pytest tests/security/test_route_auth.py -q` | `11 passed in 1.57s`; exit 0 |
| `python -m pytest tests/contract -q --basetemp .tmp/sid05-contract-final -p no:cacheprovider` | `63 passed in 18.84s`; exit 0 |
| `python -m pytest tests -q --basetemp .tmp/sid05-root-final -p no:cacheprovider` | `191 passed, 4 skipped in 66.70s`; exit 0 |
| `python -m pytest tests -q` from `services/asr-service` | `26 passed`; exit 0 |
| `python -m pytest tests -q` from `services/nlp-service` | `7 passed`; exit 0 |
| `python -m pytest tests -q` from `services/layout-service` | `2 passed`; exit 0 |
| `python -m pytest tests -q` from `services/qa-service` | `33 passed`; exit 0 |
| `python -m pytest tests -q` from `services/publish-service` | `18 passed`; exit 0 |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift`; exit 0 |
| `python scripts/check_invariants.py --rule I-A5` | `PASS no direct Groq access (0 hits, allowed 0)`; exit 0 |
| `python scripts/check_invariants.py --rule I-A2S` | `PASS shared service factory (0 hits, allowed 0)`; exit 0 |
| `python scripts/check_invariants.py --rule qa-httpx` | `PASS qa httpx`; exit 0 |
| `python scripts/check_invariants.py --rule testpaths` | `PASS pytest testpaths`; exit 0 |
| `python scripts/check_invariants.py --rule secrets` | `PASS no secrets in tracked source (0 hits, allowed 0)`; exit 0 |
| `python scripts/check_invariants.py --rule no-syspath` | Exit 1: 39 hits total — 37 pre-existing test/conftest bootstrap hits plus 2 loader hits in the new `tests/security/test_route_auth.py`; no hit in service core/routers or `packages/`. |
| `docker-compose -f infra/docker/docker-compose.dev.yml config --quiet` | exit 0; resolved config contains `INTERNAL_API_KEY` for layout and publish |
| `git diff --check` | exit 0 |

The service suite rows were run with per-suite `--basetemp` directories under `.tmp/` so Windows sandboxed test runs could write temporary files. The first sandboxed invocation of the exact security command returned `68 passed, 5 errors` because `tmp_path` could not access the system pytest temp directory; rerunning the identical command with host temp access produced `73 passed`. This was an environment permission restriction, not a test failure.

## Integrity and Scope Check

- No fixed route paths, service ports, shared schemas, seed fixtures, or generated contracts were changed.
- `services/publish-service/routers/publish.py` and the existing fixed-contract tests were inspected and left unchanged.
- No secret was added to a tracked file; the `.env.example` changes are blank placeholders and CORS documentation only.
- The only new test file is `tests/security/test_route_auth.py`; existing tests were extended, not weakened, skipped or deleted.

### Changed Files

- `packages/common_utils/security.py`
- `services/layout-service/routers/scrape.py`
- `infra/docker/docker-compose.dev.yml`
- `services/layout-service/.env.example`
- `services/publish-service/.env.example`
- `tests/security/test_security_middleware.py`
- `tests/security/test_route_auth.py`
- `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`
- `VoiceFront_Development_Plan/TRACKING/SID-05_SECURITY_EVIDENCE.md`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`
- `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`
- `VoiceFront_Development_Plan/TRACKING/BLOCKER_LOG.md`

## Findings and Decisions Needed

1. **D-08 header mismatch:** `docs/DECISIONS.md` D-08 says scraping should be gated behind `X-Internal-Token`, while D-03, the fixed API contract, the existing route implementation, and the plan for this task use `X-API-Key`. No contract was changed silently. Human/owner confirmation is needed to reconcile the D-08 wording; current verified behavior remains `X-API-Key`.
2. **B-015 residual rate-limit risk:** the limiter is process-local/in-memory and trusts the leftmost `X-Forwarded-For` value. Before multi-replica or direct internet deployment, use a trusted-proxy ingress policy and either a shared limiter store or ingress-level rate limiting. This is a recorded limitation, not an SID-05 acceptance blocker.
3. **CORS operations:** keep `ALLOWED_ORIGINS` explicit in production; a wildcard value would broaden access even though the default is restricted.

## Blockers and Carry-Forward

- No blocker prevents SID-05 acceptance.
- `B-015` remains open for the multi-replica/trusted-proxy rate-limit hardening decision; it is targeted for follow-up in `SID-08` documentation/config review and `SID-10` security regression.
- No SID-05 code task is carried forward. The architecture limitation statement and tracking records are updated.

## Integration Handoff

- Dhiren and Sarvesh should use `X-API-Key` for protected publish and scrape calls. Production must set a non-blank `INTERNAL_API_KEY`; missing configuration returns `503 AUTH_NOT_CONFIGURED`, and invalid caller keys return `401 UNAUTHORIZED`.
- Publish and scrape enforce the D-18 rate limits and body caps; clients should handle `429 RATE_LIMITED` (with `Retry-After`) and `413 REQUEST_TOO_LARGE`.
- No user authentication, roles, JWT/session behavior or multi-tenancy should be claimed; those remain deferred under the existing scope.
