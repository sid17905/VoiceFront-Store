# SAR-08 - Compose and Container Hardening Evidence

- **Date:** 2026-12-30
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-08` - Compose build/runtime and container hardening checks

## Verified Scope

- Compose graph and configuration: `infra/docker/docker-compose.dev.yml`.
- Dockerfiles: `services/asr-service/Dockerfile`, `services/nlp-service/Dockerfile`, `services/layout-service/Dockerfile`, `services/qa-service/Dockerfile`, and `services/publish-service/Dockerfile`.
- Hardening tests: `tests/security/test_container_hardening.py`.

## Measured Results

| Command | Result |
|---|---|
| `docker-compose -f infra/docker/docker-compose.dev.yml config` | Exit `0`; 283 config lines |
| `python -m pytest tests/security/test_container_hardening.py -q -p no:cacheprovider` | `10 passed, 1 skipped` |
| `python -m pytest tests/security/test_validators.py -q -p no:cacheprovider` | `28 passed` |
| `python -m pytest services/qa-service/tests -q -p no:cacheprovider` | `39 passed` |
| `docker info` | Exit `1`; daemon unavailable at `npipe:////./pipe/docker_engine` |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` |
| `ruff check --select E9,F63,F7,F82 services/qa-service/core/detect_engine.py tests/security/test_container_hardening.py` | `All checks passed!` |

## Configuration and Hardening Checks

- Compose defines exactly five services on fixed ports `8001`–`8005`: ASR 8001, NLP 8002, layout 8003, QA 8004, publish 8005.
- Every service health check targets its matching `localhost:<port>/health` endpoint.
- Shared volume targets align with runtime environment paths: `/app/runtime/generated`, `/app/runtime/repaired`, and `/app/runtime/qa`.
- Generated bundles are read-only for QA and publish; QA owns repaired bundles and QA history; publish depends on `qa-service` being healthy and receives `QA_URL=http://qa-service:8004`.
- Dockerfiles declare non-root `appuser` UID `10001`, matching `EXPOSE` and health-check ports, and use the `uvicorn` command for the service.
- The QA image is based on the Playwright Python image and installs pinned `axe-core@4.14.0`; its axe asset path matches `QA_AXE_CORE_PATH`.
- The skipped hardening test is the explicit Docker daemon availability check; all static Compose/Dockerfile checks passed.

## Runtime Limitation

- Docker build/start/runtime smoke was **not run** because the Docker daemon is unavailable on this host. This is recorded honestly as `B-014` in `BLOCKER_LOG.md`; no container runtime success is claimed.
