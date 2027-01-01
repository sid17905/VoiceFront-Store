# SID-08 Operator-Key Workflow and Documentation Evidence

- **Date measured:** 2026-12-31
- **Planned task date:** 2027-01-01
- **Owner:** Siddhesh
- **Task:** `SID-08`
- **Module:** M08/M11 Security/Docs
- **Scope:** Trace the Flutter operator-key prompt through publish, verify the plaintext-HTTP host guard and invalid-key handling, and reconcile stale status claims.
- **Result:** PASS for the operator-key acceptance criteria. Documentation reconciliation is recorded below; live AWS and Android-device proofs remain external blockers.

## Acceptance Criteria

| Criterion | Result | Evidence |
|---|---|---|
| `401` prompts for a key once and retries safely | PASS | `ChatScreen._publish()` catches `BackendException` with `statusCode == 401`, calls `_askForKey()` once, rejects cancellation/empty input, and retries the publish call once. A second `401` escapes to the outer error handler instead of prompting in a loop. |
| Keys are not persisted or logged | PASS | `_operatorKey` is an in-memory `State` field; `_save()` writes only `draft`, `pageLanguage`, `issues`, and `versions`. No client log statement references the key. Publish tests confirm invalid/valid keys are not leaked in responses or logs. |
| Documentation states actual limitations | PASS | `docs/v2/IMPLEMENTATION_COMPLETE.md` was reconciled to the measured baseline; `ARCHITECTURE_OVERVIEW.md` now documents the client key guard and in-memory-only handling. |

## Operator-Key Trace

1. `ChatScreen._publish()` calls `VoiceFrontBackendService.publish(..., apiKey: _operatorKey)`.
2. `VoiceFrontBackendService.publish()` refuses to attach a non-empty key over non-HTTPS unless `_host` is `localhost`, `127.0.0.1`, or `10.0.2.2`; this returns `403 INSECURE_API_HOST` with a safe message.
3. The request sends `X-API-Key` only when the key is non-empty.
4. Publish-service depends on `require_api_key()`. When `INTERNAL_API_KEY` is configured, missing/invalid keys return `401 UNAUTHORIZED`; production with no configured key returns `503 AUTH_NOT_CONFIGURED`.
5. On `401`, the Flutter screen prompts once. The key is reused from memory for later publish actions in the same session; it is never written to the local workspace file and is not logged.

## Documentation Discrepancy Review

| Document | Finding | Action |
|---|---|---|
| `docs/v2/IMPLEMENTATION_COMPLETE.md` | Claimed `100% Functional`, `PRODUCTION-READY`, four services, frozen 22-test count, publish stub, five Flutter screens, 25 component variants, 18 QA rules, and ready REA/Next.js integration | Rewritten with current five-service baseline, measured/limited language, 19 active QA rules, current three-screen client, and explicit blockers/deferred scope. |
| `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md` | Security section did not describe Flutter key prompt, in-memory key handling, or plaintext-HTTP guard | Added the operator-key workflow and guard details. |
| `docs/procedure/environment.md` | Still describes deferred Postgres, Redis, IndicBERT, FAISS, Next.js, and Maps variables as if active | Flagged for correction in `SID-09` (owned environment/API documentation task). |
| `README.md` | Storage and limitation statements already match the current implementation | No change required in SID-08. |
| `docs/results.md` | Contains measured test/browser evidence but needs release-candidate consolidation | Deferred to `SID-11` release-evidence aggregation. |

## Commands and Measured Results

| Command | Result |
|---|---|
| `python -m pytest services/publish-service/tests -q` | `35 passed in 5.21s`; exit 0 |
| `flutter analyze --no-pub` in `voicefront` | `No issues found!`; exit 0 |
| `flutter test --no-pub` in `voicefront` | `+17: All tests passed!`; exit 0 |

## Findings and Carry-Forward

- The client previously rejected even an empty key over remote HTTP because the guard checked `apiKey != null`; it now checks `apiKey.isNotEmpty`, so only an actually attached key is blocked.
- The guard error is now typed as `403 INSECURE_API_HOST` rather than an error with no code/message.
- `B-006` (live AWS smoke), `B-014` (Docker runtime), and `B-015` (process-local rate limiter/forwarded-header trust) remain open external/operational blockers.
- No fixed route, port, schema, service split, or auth scope changed.

## Changed Files

- `voicefront/lib/services/voicefront_backend_service.dart`
- `docs/v2/IMPLEMENTATION_COMPLETE.md`
- `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`
- `VoiceFront_Development_Plan/TRACKING/SID-08_OPERATOR_KEY_EVIDENCE.md`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`
- `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`
