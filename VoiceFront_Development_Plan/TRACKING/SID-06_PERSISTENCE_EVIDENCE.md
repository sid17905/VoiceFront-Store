# SID-06 Persistence Verification Evidence

- **Date measured:** 2026-12-29
- **Planned task date:** 2026-12-30
- **Owner:** Siddhesh
- **Task:** `SID-06`
- **Module:** M08 Data/Security
- **Scope:** Persistence decision and unused-helper closure for SQLAlchemy, JWT and tenant helpers.
- **Result:** PASS for all three acceptance criteria. No server-side persistence, user accounts, JWT/session auth or multi-tenancy is implemented or claimed. Legacy design docs and env templates remain documented carry-forward findings.

## Acceptance Criteria

| Criterion | Result | Evidence |
|---|---|---|
| No documentation claims unimplemented persistence | PASS | `README.md` and `ARCHITECTURE_OVERVIEW.md` now list the actual storage (Flutter local JSON, filesystem bundles, QA SQLite and S3/CloudFront artifacts), state which persistence is not implemented, label the three helpers as unwired placeholders, and mark legacy design notes as planning history. Helper docstrings no longer imply active persistence or authentication. |
| Scope decision is explicit | PASS | Release decision recorded here and in `TRACKING/CHANGE_LOG.md`: defer user accounts and the server-side shop/account DB unless an owner explicitly changes scope; apply `D-03` (API-key-only) and `D-09` (QA SQLite only; no Postgres/Redis); keep `D-13` (`shop_id` accepted but ignored) unchanged. |
| No unused code is deleted without approval | PASS | `database.py`, `auth.py` and `tenant.py` contain no runtime imports/usages; all code remains in place. Only docstrings were updated. No helper, model, function or dependency was removed. |

## Helper Usage Audit

| Helper | Defined symbols | Runtime imports/usages | Declared dependencies | Disposition |
|---|---|---|---|---|
| `packages/common_utils/database.py` | `DATABASE_URL`, `engine`, `SessionLocal`, `Base`, `StorefrontModel`, `init_db()` | 0 | `sqlalchemy` absent from `packages/pyproject.toml` and every `services/*/requirements.txt` | Unwired design placeholder; retained without deletion; not active storage |
| `packages/common_utils/auth.py` | `_secret()`, `create_access_token()`, `decode_access_token()`, `get_password_hash()`, `verify_password()` | 0 | `python-jose` and `passlib[bcrypt]` absent from all dependency files | Unwired future-auth placeholder; retained; not user authentication; token helpers fail closed when `JWT_SECRET_KEY` is missing or blank |
| `packages/common_utils/tenant.py` | `TenantConfig`, `get_tenant_branding()` | 0 | none | Unwired synthetic placeholder; returns `Enterprise Store ({tenant_id})` and `{tenant_id}.voicefront.shop`; not multi-tenancy or custom-domain routing |

## Release Scope Decision

1. User accounts, login/registration, JWT/session authentication, roles and multi-tenancy remain deferred unless an owner explicitly changes scope (`D-03`).
2. A server-side shop/account/version database remains deferred. No Postgres or Redis is part of this release (`D-09`).
3. QA SQLite is optimization state only (`rule_failures`, `fix_store`, `verified_patches`); it is not an application, shop or account database.
4. `shop_id` remains accepted-but-ignored; persistence or removal still requires the human sign-off recorded in `D-13`.
5. Unused helper modules are retained and clearly labeled. Deleting them requires approval; no code was removed.

No new scope decision is required because `D-03`, `D-09` and `D-13` already define this boundary. No `DECISION NEEDED` entry was added.

## Actual Storage Boundaries

| Store | Implementation | Location / configuration | Data held | Not used for |
|---|---|---|---|---|
| Flutter local workspace | `DraftStore` in `voicefront/lib/services/account_manager.dart`; persisted by `voicefront/lib/screens/chat_screen.dart` | `voicefront-workspace.json` in the platform application-documents directory, written through a `.tmp` file and rename | Draft spec, page language, validation issues and local storefront versions | Account history, server sync or multi-device access |
| Generated HTML bundles | `store_bundle()` / `load_bundle()` in `packages/common_utils/bundles.py` | `LAYOUT_BUNDLE_DIR`, default `.voicefront/bundles/generated`; Compose `generated-bundles` volume | Immutable UUIDv4 `<version>.html` files | Relational metadata, ownership or user accounts |
| Repaired HTML bundles | Same bundle helpers | `QA_REPAIRED_BUNDLE_DIR`, default `.voicefront/bundles/repaired`; Compose `repaired-bundles` volume | Immutable repaired `<version>.html` files | Overwriting generated bundles or account history |
| Seed bundles | `SEED_BUNDLES` in `packages/common_utils/bundles.py` | `data/seed/rendered_bundles` | Read-only demo/E2E HTML fixtures | User-generated content or persistence |
| QA history SQLite | Stdlib `sqlite3` in `services/qa-service/core/history.py` and `learn_engine.py` | `QA_HISTORY_PATH`, default `services/qa-service/qa_history.db`; Compose `qa-history` volume at `/app/runtime/qa/history.db` | `rule_failures`, `fix_store` and `verified_patches` (rule IDs, timestamps, structural signatures and reuse counts) | Shop, account, spec, version or QA-report records |
| Published artifacts | `services/publish-service/core/s3_uploader.py` | Configured S3 bucket at `storefronts/{version_id}/index.html`; configured CloudFront distribution | Published HTML bytes and a live URL derived from the S3 key | Database record of publication |

## Required Failure-Mode Probes

| Failure mode | Result | Evidence / residual risk |
|---|---|---|
| Stakeholder expects server-side account history | PASS (mitigated) | `README.md` and `ARCHITECTURE_OVERVIEW.md` state that `voicefront-workspace.json` is device-local and that no server-side shop/account database exists. No code adds server persistence. Legacy planning docs remain a carry-forward documentation risk for `SID-08`. |
| JWT helper implies authentication exists | PASS | `auth.py` now explicitly says it is an unwired future-auth placeholder; README and architecture state that no user accounts, JWT/session auth or multi-tenancy exist. Repository imports and declared dependencies are both zero. The prior docstring claim that importing raises without `JWT_SECRET_KEY` was corrected: only token helpers require the secret and fail closed when it is missing/blank. |
| SQLite QA history is mistaken for application database | PASS | Documentation names the three QA tables and states that the file stores optimization/repair-reuse state only, not shops, accounts, specs or versions. The Compose mount is scoped to QA only. |

## Commands and Measured Results

| Command | Measured result |
|---|---|
| Repository-wide persistence closure check (PowerShell pass-wrapper over the three raw searches below; exits 0 only when all three have zero matches) | `PASS helper imports: 0 matches`; `PASS helper symbol usages: 0 matches`; `PASS helper dependencies: 0 matches`; final exit 0 |
| `git grep -n -E "common_utils\.(database|auth|tenant)|from [^ \r\n]*(database|auth|tenant) import|import [^ \r\n]*\b(database|auth|tenant)\b" -- '*.py'` | No matches; exit 1 (git grep no-match sentinel) |
| `git grep -n -E "init_db|StorefrontModel|create_access_token|decode_access_token|get_password_hash|verify_password|get_tenant_branding|TenantConfig" -- ':!packages/common_utils/database.py' ':!packages/common_utils/auth.py' ':!packages/common_utils/tenant.py' ':!VoiceFront_Development_Plan' ':!docs'` | No matches; exit 1 (git grep no-match sentinel) |
| `git grep -n -i -E "sqlalchemy|python-jose|passlib|bcrypt" -- packages/pyproject.toml 'services/*/requirements.txt'` | No matches; exit 1 (git grep no-match sentinel) |
| `git grep -n -E "DATABASE_URL|REDIS_URL|JWT_SECRET_KEY|JWT_SECRET|QA_HISTORY_PATH|QA_FAISS_INDEX_PATH" -- ':!VoiceFront_Development_Plan' ':!docs'` | Exit 0; matched helper definitions, legitimate `QA_HISTORY_PATH` wiring/tests, and stale `DATABASE_URL`/`REDIS_URL`/`QA_FAISS_INDEX_PATH` entries in the publish and QA `.env.example` files |
| `python -m py_compile packages/common_utils/database.py packages/common_utils/auth.py packages/common_utils/tenant.py` | Exit 0 |
| `git diff --check` | Exit 0; only CRLF normalization warning for `ARCHITECTURE_OVERVIEW.md` |
| `python scripts/check_invariants.py --rule secrets` | `PASS no secrets in tracked source (0 hits, allowed 0)`; exit 0 |

## Findings and Decisions Needed

1. **Stale env templates (carry-forward):** `services/publish-service/.env.example:6` and `services/qa-service/.env.example:6-11` still declare `DATABASE_URL=postgresql://...`, `REDIS_URL` and `QA_FAISS_INDEX_PATH`. Runtime code does not read those values, but they imply unused infrastructure. They are outside SID-06 owned files; reconcile under `SID-08` (documentation/config) and `SAR-06` (repair-learning scope).
2. **Legacy design documents (carry-forward):** `docs/procedure/data.md`, `docs/procedure/environment.md`, `docs/procedure/integration.md`, `docs/procedure/deployment.md`, `docs/procedure/VoiceFront_Store_PROJECT_ABSTRACT.md`, `docs/v2/MASTER_PLAN_V2_FINAL.md` and `docs/v2/IMPLEMENTATION_COMPLETE.md` still contain planning-level Postgres/Redis/FAISS descriptions. README and architecture now identify `docs/procedure/` and `docs/v2/` as planning history; full reconciliation/archival belongs to `SID-08` (`I-D3`/`I-P3` prevented out-of-scope edits here).
3. **Auth docstring correction:** `packages/common_utils/auth.py` previously claimed importing raises without `JWT_SECRET_KEY`; actual behavior is that importing is safe and token helpers call `_secret()` and fail closed. No runtime behavior changed.
4. **D-13 remains open:** `shop_id` remains accepted-but-ignored because server-side persistence is deferred. Removal or persistence still needs human sign-off.

## Blockers and Carry-Forward

- No blocker prevents SID-06 acceptance.
- `B-008` remains open for deferred-feature scope; this task adds the current-storage clarification and records the stale-doc/config cleanup.
- Carry-forward: `SID-08` (2027-01-01) documentation reconciliation and `.env.example` cleanup; `SAR-06` (2026-12-30) QA repair-learning/env vars; optional human decision on `D-13`.
- No SID-06 code task is carried forward.

## Integration Handoff

- `DHI-07`: Flutter persistence is the device-local `voicefront-workspace.json` only; do not assume server restore or account history.
- `SAR-05` / `DHI-07`: QA SQLite stores optimization state only; do not use it for shop, account, version or QA-report records.
- Publish creates no database record; the live URL is derived from the uploaded S3 key.
- `SID-08` and `SAR-06`: remove or accurately comment the stale Postgres/Redis/FAISS references in env templates and legacy design docs.

## Changed Files

- `packages/common_utils/database.py`
- `packages/common_utils/auth.py`
- `packages/common_utils/tenant.py`
- `README.md`
- `VoiceFront_Development_Plan/PROJECT_DOCUMENTATION/ARCHITECTURE_OVERVIEW.md`
- `VoiceFront_Development_Plan/TRACKING/SID-06_PERSISTENCE_EVIDENCE.md`
- `VoiceFront_Development_Plan/TRACKING/PROGRESS_TRACKER.md`
- `VoiceFront_Development_Plan/TRACKING/CHANGE_LOG.md`
