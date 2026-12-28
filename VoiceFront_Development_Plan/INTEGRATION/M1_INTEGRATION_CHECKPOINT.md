# M1 Integration Checkpoint (IC-1) - Artifact Lifecycle and Service Health

- **Date measured:** 2026-12-27
- **Planned task date:** 2026-12-28
- **Owner:** Siddhesh
- **Task:** `SID-04`
- **Scope:** M01/M09 - artifact lifecycle, version headers, bundle storage, five-service health and cross-service import boundary.
- **Result:** PASS with recorded environment limitations. The artifact lifecycle is verified with offline fallback and stubbed AWS; live Groq, live AWS and Docker runtime execution were not available in this environment.

## Lifecycle Diagram

```text
POST /v1/layout/generate
  -> render HTML (locale-aware)
  -> store_bundle(html)
       generated directory: LAYOUT_BUNDLE_DIR
       file: <uuid-v4>.html (fresh UUID, never overwrites)
  -> 200 response + X-Storefront-Version: <generated-uuid>

POST /v1/qa/run
  -> load_bundle(version_id)
       lookup order: generated -> repaired -> data/seed/rendered_bundles
  -> audit HTML
  -> if auto_repair and a confirmed repair exists:
       re-audit candidate
       preserve storefront facts (body text, links, JSON-LD)
       store_bundle(candidate, repaired=True)
         repaired directory: QA_REPAIRED_BUNDLE_DIR
         file: <separate-uuid-v4>.html
       response + X-Storefront-Version: <repaired-uuid>
  -> original generated artifact remains unchanged

POST /v1/publish
  -> load_bundle(version_id) (generated or repaired revision)
  -> fresh HTTP QA call to QA_URL with auto_repair=false
  -> reject on failed QA (409 PUBLISH_QA_NOT_PASSED) or unavailable QA (502 PUBLISH_QA_UNAVAILABLE)
  -> upload exact loaded UTF-8 bytes to
       storefronts/<version_id>/index.html
  -> return live URL matching that key
```

### Bundle Directory and Header Contract

| Item | Value | Evidence |
|---|---|---|
| Generated bundle directory | `LAYOUT_BUNDLE_DIR`; default `.voicefront/bundles/generated` | `packages/common_utils/bundles.py:5-6`, `services/layout-service/routers/generate.py:95` |
| Repaired bundle directory | `QA_REPAIRED_BUNDLE_DIR`; default `.voicefront/bundles/repaired` | `packages/common_utils/bundles.py:6-7`, `services/qa-service/routers/qa.py:122` |
| Seed/read-only fixtures | `data/seed/rendered_bundles` | `packages/common_utils/bundles.py:8-9` |
| Lookup order | generated -> repaired -> seed | `packages/common_utils/bundles.py:54-63` |
| Layout version header | `X-Storefront-Version: <UUIDv4>` | `services/layout-service/routers/generate.py:95,106` |
| QA repaired revision header | `X-Storefront-Version: <repaired UUIDv4>` when a repair is stored | `services/qa-service/routers/qa.py:122` |
| Publish QA gate | Fresh QA call with `auto_repair=false`; failed/unavailable QA blocks upload | `services/publish-service/routers/publish.py:32-44,61` |
| Compose shared volumes | Layout writes `generated-bundles`; QA reads generated read-only and writes `repaired-bundles`; publish reads both read-only | `infra/docker/docker-compose.dev.yml:63-125` |

## Five-Service Health Evidence

Services were started as isolated uvicorn processes on fixed ports with `PYTHONPATH=F:\VoiceFront-Store\packages`, `ENV=dev`, `LOG_LEVEL=INFO`, `GROQ_API_KEY=''`, `ASR_MODE=live`, workspace-local bundle/history paths, and `QA_CHROMIUM_CHANNEL=chrome` for browser QA.

| Port | Service | HTTP status | Measured health payload |
|---:|---|---:|---|
| 8001 | `asr-service` | 200 | `{"status":"ok","service":"asr-service","version":"2.0.0","mode":"live","groq_api":"simulator"}` |
| 8002 | `nlp-service` | 200 | `{"status":"ok","service":"nlp-service","version":"2.0.0","groq_api":"heuristic-fallback","model":"openai/gpt-oss-120b"}` |
| 8003 | `layout-service` | 200 | `{"status":"ok","service":"layout-service","version":"2.0.0","templates_available":6,"components_available":84}` |
| 8004 | `qa-service` | 200 | `{"status":"ok","service":"qa-service","version":"2.0.0","rules_loaded":19}` |
| 8005 | `publish-service` | 200 | `{"status":"ok","service":"publish-service","version":"0.1.0"}` |

All five processes were stopped after the checkpoint; no service remained listening on ports 8001-8005.

## Offline Text Pipeline Evidence

- NLP `POST /v1/nlp/extract` with `Asha Pharmacy. Thermometer Rs 120. Open 9 AM to 7 PM. WhatsApp 919876543210.` returned shop `Asha Pharmacy`, category `pharmacy`, one product, and `is_valid=true` using the offline heuristic fallback.
- Layout `POST /v1/layout/generate` with `Accept-Language: mr` returned HTTP 200, template `pharmacy`, `X-Storefront-Version: fb5d32f5-aadf-48eb-8634-425c8caf3509`, `Content-Language: mr`, HTML length 6099 bytes, and a generated file of 6099 bytes at the matching version path.
- QA `POST /v1/qa/run` for that version returned `PASSED`, `passed=true`, total violations 0, critical violations 0, repaired count 0.
- QA SQLite history was created and populated with rule-failure and patch-store records (`rule_failures=20`, `fix_store=1`) in the isolated workspace.

## Repair and Publish Gate Evidence

| Probe | Measured result |
|---|---|
| Layout -> QA on valid version `80952f6b-553a-4022-a1d5-5064e283837f` | Layout generated 6330 bytes; QA returned `200 PASSED`. |
| Publish valid version without AWS configuration | `503 PUBLISH_NOT_CONFIGURED` (`S3 and CloudFront configuration is required.`). |
| Publish failed QA fixture `fixture-bad` | `409 PUBLISH_QA_NOT_PASSED`; no upload. |
| Publish missing version | `404 PUBLISH_BUNDLE_NOT_FOUND`. |
| Publish traversal `../etc/passwd` | `400 PUBLISH_INVALID_REQUEST`. |
| QA repair of broken `repair-example` | `200 REPAIRED`, repaired count 1, header `a117c550-72dd-43b3-98a4-6544bc9f48a7`; deterministic note `Confirmed by browser re-audit`; original generated file untouched; repaired file stored separately (188 bytes); QA on the repaired revision returned `200 PASSED`. |
| Publish repaired artifact with stubbed AWS | `200`, live URL `https://storefront.example.test/storefronts/repaired-only/index.html`; uploaded bytes equal repaired bytes (60 bytes). |
| Publish freshly generated artifact with stubbed AWS | `200`, live URL `https://storefront.example.test/storefronts/87b00bd5-c098-48de-9af1-cb3450ab43e4/index.html`; uploaded bytes equal returned HTML. |

The stubbed AWS publisher ran as an isolated process on port 8006 with S3/CloudFront clients replaced by capture stubs; the real publisher code path performed the QA gate and byte upload.

## Automated Verification

Commands were run from `F:\VoiceFront-Store` with the workspace Python environment.

| Command | Result |
|---|---|
| `python -m pytest tests -q --basetemp .tmp/pytest-root-final2 -p no:cacheprovider` | `174 passed, 4 skipped` (offline browser-gated lifecycle test skipped; measured after adding the SID-04 checkpoint and bundle-lifecycle tests). |
| `python -m pytest tests/contract -q` | `63 passed`. |
| `python -m pytest tests/e2e/test_integration_checkpoint.py -q` | `2 passed, 1 skipped` offline. |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_integration_checkpoint.py -q` | `1 passed, 2 skipped` (lifecycle browser test passed). |
| `RUN_BROWSER_PIPELINE=1 QA_CHROMIUM_CHANNEL=chrome python -m pytest tests/e2e/test_versioned_publish.py -q` | `2 passed`. |
| `docker-compose -f infra/docker/docker-compose.dev.yml config` | Exit 0; 280 lines of resolved Compose configuration. |
| Cross-service import check (`test_services_do_not_import_each_other`) | PASS; no service imports another service directly (`I-A6`). |

## Compose and Environment Limitations

- `docker-compose -f infra/docker/docker-compose.dev.yml config` passed, but the Docker daemon was unavailable (`npipe:////./pipe/docker_engine` could not be reached), so containers were not started. The `docker compose` v2 plugin is also absent; `docker-compose` v5.6.0 was used for config validation.
- `python scripts/verify_step.py F1` failed on Windows because its Python subprocess could not resolve the `flutter` command (`.bat` resolution); direct Flutter verification on the same host passed: `flutter analyze --no-pub --fatal-infos` reported no issues and `flutter test --no-pub` passed 9 tests.
- Browser QA used the documented `QA_CHROMIUM_CHANNEL=chrome` workaround for the Playwright managed-browser mismatch (B-003). The release scope remains the 19 active rules; no unimplemented rule is counted as passing.
- Live Groq extraction and live S3/CloudFront publication were not executed because no credentials were provided. Offline NLP fallback/simulator behavior and stubbed AWS publication are the measured evidence.
- `python scripts/check_invariants.py --rule secrets` passes after excluding the ignored `branches/` integration worktrees from the scan. `python scripts/check_invariants.py --rule no-syspath` still reports 37 pre-existing hits under `tests/` and service test/conftest bootstraps; no hit was found in service core/routers/packages.

## Acceptance Criteria Check

| Criterion | Status | Evidence |
|---|---|---|
| All five health endpoints respond | PASS | Health table above; `test_all_five_health_endpoints_and_offline_text_pipeline` asserts status, service identity, version, extras and `X-Request-ID`. |
| Version headers and bundle paths agree | PASS | Layout UUID header/path, QA repaired header/separate path, and publish exact-version byte upload verified in live probes and `test_artifact_lifecycle_layout_qa_repair_publish`. |
| No service imports another service directly | PASS | AST check `test_services_do_not_import_each_other` passes. |
| M1 evidence is recorded | PASS | This report plus `TRACKING/PROGRESS_TRACKER.md`, `TRACKING/CHANGE_LOG.md`, and `TRACKING/BLOCKER_LOG.md`. |

## Integration Handoff

- Dhiren can rely on the verified version contract and repaired-version header for `DHI-07`.
- Sarvesh can rely on the separate repaired bundle directory, fresh QA gate, and exact-byte publication behavior for `SAR-05`/`SAR-07`.
- Aayush can rely on the offline NLP fallback and layout version contract for voice/NLP integration work.
- Follow-up infrastructure work remains with `SAR-08` for Compose runtime execution once a Docker daemon is available.
