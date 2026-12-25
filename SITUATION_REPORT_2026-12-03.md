# VoiceFront-Store — Current Situation Report

**Generated:** 2026-12-03 · **Repo:** `F:\VoiceFront-Store` · **Branch:** `main`
**Latest commit:** `e8a586b` — *feat(layout,nlp,flutter): dynamic palette variation, SVG icons, schema heuristics and null stripping* (2026-10-19)
**Remote:** `https://github.com/sid17905/Voicefront-Store.git`
**Audience:** a new agent/model ("sol 6.2") or teammate who needs to understand this project quickly and safely.

---

## 1. TL;DR (read this first)

- **What it is:** a *prompt → storefront website* pipeline. An English retail prompt is parsed into a shared `StorefrontSpec` (Pydantic), rendered into a responsive HTML storefront, audited for WCAG/structural accessibility with Playwright + axe-core, then uploaded to a private S3 bucket fronted by CloudFront.
- **Shape:** five independently deployable FastAPI services on fixed ports, plus a Flutter client and shared Python packages.
- **Maturity:** strong semester-project core. Not production-ready. Several "designed but stubbed" modules (SORT/LEARN repair, live publish QA gate, multilingual ASR).
- **Health today (verified by running tests on 2026-12-03):** `175 passed, 1 failed, 1 skipped` across the project. The single failure is a **real NLP fallback regression** (shop-name accuracy = 0.0 vs a 0.40 threshold). See §4.
- **Biggest gotchas for a new agent:** (a) you must run each service's tests *from inside its own directory* — every service defines a Python module named `core`, so root-level collection collides; (b) `.env` exists but pytest does not auto-load it, so tests run in offline `fallback` mode; (c) real QA needs Chromium + axe-core; (d) never edit `.env`, fixtures, or `docs/*.md` casually — see the repo rules in §6.
- **Golden rule from the repo itself:** prove things by running them. Do not quote a target as a result. No feature is "done" unless `docs/proofs.json` has a passing proof.

---

## 2. What the project is

A five-stage pipeline:

| Stage | Service | Port | Responsibility | Endpoint |
|---|---|---|---|---|
| 1 | `asr-service` | 8001 | Audio → transcript via Groq Whisper (English) | `POST /v1/asr/transcribe` |
| 2 | `nlp-service` | 8002 | Prompt → validated `StorefrontSpec` via Groq LLM + rule-based fallback | `POST /v1/nlp/extract` |
| 3 | `layout-service` | 8003 | Spec → responsive HTML (Jinja2 templates + palette + components) | `POST /v1/layout/generate`, `POST /v1/layout/scrape` |
| 4 | `qa-service` | 8004 | Multi-viewport axe-core audit + deterministic repair | `POST /v1/qa/run` |
| 5 | `publish-service` | 8005 | Bundle validation → S3 upload → CloudFront invalidation → URL | `POST /v1/publish` |

Every service exposes `GET /health`. Shared code lives in:
- `packages/schemas/` — `entity_types.py` is the **single source of truth** for `StorefrontSpec`; JSON Schema/TypeScript are generated, never hand-edited.
- `packages/common_utils/` — shared Groq client, service app factory, security middleware, validators, URL guard.

Client: `voicefront/` is a Flutter app (chat-first UI) that calls NLP + layout and can display/publish results.

---

## 3. Verified current state (what actually runs today)

I ran the suites on this machine (2026-12-03). Results are from real runs, not the docs:

| Suite | Command location | Result |
|---|---|---|
| Root integration/contract/security | `F:\VoiceFront-Store` → `python -m pytest tests` | **120 passed, 1 skipped** |
| `qa-service` | `services/qa-service` | **23 passed** |
| `asr-service` | `services/asr-service` | **11 passed** |
| `publish-service` | `services/publish-service` | **13 passed** |
| `layout-service` | `services/layout-service` | **2 passed** (large suite is wrapped in 2 aggregate tests) |
| `nlp-service` | `services/nlp-service` | **6 passed, 1 failed** (`test_gold_set_extraction`) |
| **Total** | | **175 passed, 1 failed, 1 skipped** |

> Environment note: bare `pytest` at repo root fails *collection* because all five services contain a module named `core`. This is documented in `CLAUDE.md` and `docs/ROOT...` warnings. Run per-service, or run only `tests/` from root.

> Sandbox note: this machine's `%TEMP%` was not writable under the sandbox, producing `PermissionError: ...pytest-of-user`. Redirect it to a workspace folder before running:
> `$env:TEMP="F:\VoiceFront-Store\.tmp"; $env:TMP=$env:TEMP`

---

## 4. Active defect: NLP fallback shop-name regression (must-fix)

**Symptom:** `services/nlp-service/tests/integration/test_schema_f1.py::test_gold_set_extraction` fails:

```
mode=fallback n=10
schema validity : 0.900
shop_name acc   : 0.000   <-- threshold is >= 0.40 in fallback
category acc    : 0.900
product recall  : 0.967
```

**Cause:** commit `e8a586b` changed `_heuristic_fallback_extractor()` in `services/nlp-service/core/schema_builder.py`:
- It removed the bare `"is"` trigger from the shop-name regex.
- It replaced the else-branch `f"{words[0]} {words[1]}"` with `f"My {category.title()} Store"`.

The gold prompts in `data/seed/storefront_specs/gold/prompts.json` mostly do **not** contain "called/named/name is" (e.g. *"The Daily Fresh Bakery. Sourdough Bread Rs 180…"*), so the fallback now always returns `"My Food Store"`/`"My Electronics Store"` → **0% shop-name accuracy**.

**Impact:** offline/demo mode no longer extracts real business names; `docs/results.md` still records `shop-name accuracy = 0.600`, so **docs now contradict the code**. This is exactly the kind of drift `docs/INVARIANTS.md` I-D1/I-D2 forbids.

**Fix direction (suggested, not yet applied):** restore a first-sentence / first-N-words heuristic when no marker is present, and keep `"My <Category> Store"` only as a last resort. Then re-run the gold test and update `docs/results.md` with the measured value. Do **not** weaken the test (invariant I-T1).

---

## 5. Documentation map (what to read, and why)

This repo is doc-heavy. Read in this order for a fast, accurate mental model.

### Orientation / rules (read these before editing)
- `README.md` — 2-minute project summary, service table, quickstart, honest limitations.
- `CLAUDE.md` — agent operating rules: read invariants + decisions first, run graph steps, only touch allowed files, never push/apply Terraform/edit `.env`/delete fixtures.
- `docs/INVARIANTS.md` — **what you may not change** (architecture, ports, routes, schema SSOT, security, test integrity, claims). Invariant IDs are stable; cite them in PRs.
- `docs/DECISIONS.md` — **decisions you may not invent** (D-01…D-20): delete orphan Flutter screens, URL scheme, API-key auth scope, measure-first thresholds, no Terraform apply, SQLite persistence, English-only, etc.
- `docs/AGENT_CONTRACT.md` + `docs/proofs.json` — the step registry and the exact proof command for each step. A step is done only when its command exits 0.

### Status / history / audit
- `docs/AUDIT_2026-10-18_GRADED.md` — the big evidence-based audit (12 areas, grades, weighted **C+ ≈ 69%**). Best single snapshot of "what was wrong".
- `docs/CHANGELOG_2026-10-18.md` — what changed during remediation.
- `docs/REMEDIATION_PLAN_TO_A_PLUS.md` — the fix plan by phase (S security, L layout, Q QA, A ASR, N NLP, P publish, I infra, F Flutter, T tests, D docs). §15 holds the honest-limitations list.
- `docs/ARCHITECTURE_REPAIRS.md` — the structural A1–A4 fixes (one Groq client, one app factory, schema drift check, remove `sys.path` hacks).
- `docs/state.json` — per-step green/red status from the last verification run. **Note:** several layout steps (S5–S9) are still `red` because the referenced test files were renamed/consolidated; treat this file as historical, not gospel.
- `docs/results.md` — measured metrics. Rows are honest: NLP numbers are fallback-mode; WCAG/Lighthouse/live latency are explicitly *not measured*.
- `docs/proofs.json` — machine-readable proof registry.
- `docs/UPDATES.md` — small changelog; one removed feature is struck through (template switching never existed).

### Planning / v2
- `docs/_planning_audit/00_INDEX.md` — index of the planning/audit package; 60-second picture; open decisions.
- `docs/_planning_audit/01_PROJECT_AUDIT.md` — evidence-based status per service/frontend/infra/tests.
- `docs/_planning_audit/02_DOCS_COMPARISON_PREVIOUS_VS_LATEST.md` — original procedure docs vs the v2 "prompt-first" pivot.
- `docs/_planning_audit/07_FIVE_PHASE_SCOPE_AND_PRESENTATION_PLAN.md` — master scope: phase table, English-only decision, acceptance criteria A1–A5.
- `docs/v2/MASTER_PLAN_V2_FINAL.md` — v2 architecture/implementation plan.
- `docs/v2/IMPLEMENTATION_COMPLETE.md` — optimistic "complete" summary. **Treat its claims with care**; it predates the audit and overstates completeness (e.g. publishing).
- `docs/v2/rea_integration_*.md` — REA (Reverse Engineer Anything) MCP integration notes; optional tooling, not core pipeline.

### Procedure / specification
- `docs/procedure/VoiceFront_Store_PROJECT_ABSTRACT.md` — formal abstract.
- `docs/procedure/api_contracts.md` — request/response shapes (contract wins over code; see D-12).
- `docs/procedure/{flow,files,data,deployment,environment,hardware,integration,security,testing,milestones}.md` — design details.
- `docs/procedure/person_{a,b,c,d}_*.md` — per-track deliverables.
- `docs/procedure/procedure_plan.md` — numbered step plan (steps referenced by QA Phase 3/4 TODOs).
- `docs/procedure/team_phase_plan.md` — team/phase allocation.

### Report / submission artifacts
- `docs/PROJECT_REPORT_BE.md` — the B.E. report (Chapters 1–6, FR-1…FR-9, NFR-1…NFR-5, Tables 4.1–4.4, references).
- `docs/DECK_CHANGES_v2.md` — required deck edits.
- `PERSON_D_README.md` — Person D's Phase 0/1 deliverables, known limitations, and the `common-utils` vs `common_utils` naming issue.
- `T.E.-Project-Report-25-26.docx`, `VoiceStorefront_v2 (1).pptx`, `VoiceStorefront_v2 (2).pdf`, `docs.zip` — submission binaries at repo root; they are **ignored by git** (correct per D-17). Don't commit them.
- `docs/papers/` — 20 reference papers (Whisper, Indic ASR, WCAG 2.2, web accessibility, LLM repair, etc.).

---

## 6. Repo rules a new agent must respect

From `CLAUDE.md`, `docs/INVARIANTS.md`, `docs/DECISIONS.md`:

- **Do not change:** the five-service split, fixed ports (8001–8005), fixed route paths, or the schema SSOT.
- **No new direct Groq calls** outside `packages/common_utils/groq_client.py`.
- **Services must not import each other** — HTTP only.
- **No new heavy deps** (torch/faiss/transformers) without a recorded decision.
- **Never weaken/delete tests or edit fixtures** to make a proof pass. Fix code or raise a `DECISION NEEDED`.
- **Never edit `.env`, push, run `terraform apply`, rotate keys, or delete fixtures.** Those are human actions.
- **Docs edits** are only allowed in steps D1–D7; code PRs may not touch `docs/*.md` except changelog/state.
- **Anti-hallucination:** run it, record the measured value next to the threshold. If a proof fails twice for the same reason, stop and report.
- If an invariant and a task conflict, write a `DECISION NEEDED` and stop.

---

## 7. Component-by-component status

### NLP (`services/nlp-service`)
- Real Groq path + Pydantic validation loop + offline regex fallback. Solid.
- **Regression:** fallback shop-name extraction broken (§4). Gold set: validity 0.90, category 0.90, recall 0.967, shop-name 0.0.
- Live-mode metrics are unmeasured (needs `GROQ_API_KEY` in the test process).

### Layout (`services/layout-service`)
- 5 category Jinja2 templates + `_fallback.jinja2`, palette engine, component picker, renderer, scrape route.
- XSS/JSON-LD/traversal/scrape-guard tests live at root `tests/layout` and `tests/security` and pass.
- Component library (`data/component-library/`, 84 variants: nav 22, hero 26, product_grid 19, contact 17) exists with provenance; **verify it is actually consumed** before claiming it (the audit once found `render_components()` ignoring its argument).

### QA (`services/qa-service`)
- Real Playwright + injected axe-core across 5 viewports, 18 rules (11 axe + 7 structural).
- Deterministic repair now wired; SORT is a pass-through and LEARN is a no-op (Phase 3/4 TODOs).
- Repairs are node-anchored after remediation; `passed` = "no critical violations" (D-19).
- Real-browser render was historically unverified in sandboxes (no Chromium/axe CDN). Run it on a machine with `playwright install chromium` and `npm install axe-core`.
- Tests: 23 pass with fakes/mocks; that does not prove a real browser run.

### ASR (`services/asr-service`)
- Groq Whisper English transcription, audio validation, size/type checks, fallback simulator.
- No real audio benchmark committed → WER unmeasured. `ASR_MODE=live` by default (D-10); simulator must be explicit.

### Publish (`services/publish-service`)
- Real boto3 upload → CloudFront invalidation → poll → return URL; fails closed.
- Server-side QA gate shape exists, but it historically returned `True` unconditionally; confirm it is now effective before claiming NFR-5 ("never publish a failed bundle").
- No live AWS smoke test recorded in-repo (needs a dev bucket + creds).

### Schemas (`packages/schemas`)
- Pydantic `entity_types.py` is SSOT; JSON Schema generated. Schema-drift check (`scripts/check_invariants.py --rule schema-drift`) passes.

### Flutter client (`voicefront/`)
- Trimmed to 9 tracked files (`main.dart`, `chat_screen.dart`, `webview_screen.dart`, services/theme/widgets). Orphan screens were removed per D-01.
- Chat → NLP → layout path works; chat edits, real QA call, and real publish have historically been weak spots — verify against current code before claiming.

### Infrastructure (`infra/`)
- `docker/docker-compose.dev.yml` now defines **all five services**, healthchecks use `python urllib` (no `curl` dependency), and includes `publish-service`.
- `terraform/s3_cloudfront.tf` is now **private S3 + CloudFront + OAC** (corrected from the old public bucket). Still requires human `terraform apply` (D-05).
- CI: `.github/workflows/ci.yml` runs per-service pytest, ruff lint/format, docker compose build, and Flutter analyze/test.

### Tests
- Root `tests/`: contract, e2e, eval, layout, security. 120 pass, 1 skip.
- `pytest.ini` restricts `testpaths = tests services` to avoid collecting `scrapy/`.
- `scrapy/` is a nested 42 MB clone and is **not** project source — leave it alone (D-16).

### Data
- `data/constraint-rules/` — 19 JSON files (18 rules + likely an index).
- `data/seed/rendered_bundles/` — 2 fixtures (`fixture-good.html`, `fixture-bad.html`).
- `data/seed/storefront_specs/gold/` — 10 gold prompts.
- `data/templates/`, `data/design-reference/`, `data/rea-analysis/`.

---

## 8. Docs vs reality (claims-integrity watchlist)

The audit's core lesson: many docs overclaim. Current watch items:

- `docs/results.md` says shop-name accuracy **0.600**; measured today is **0.000**. Update after fixing §4.
- `docs/v2/IMPLEMENTATION_COMPLETE.md` says "100% functional / all passing / publishing ready". This predates the audit; publishing and repair learning are not fully real.
- `docs/state.json` marks layout steps S5–S9 `red` for missing test files that were later consolidated — historical, not current truth.
- `docs/UPDATES.md` is small and mostly honest (it strikes through the never-built template-switching feature).
- The graded audit scored **C+ (~69%)**; remediation commits since then addressed most security (S1–S12), architecture (A1–A4), QA (Q1–Q8), and Flutter (F1–F10) items. Re-grade if you need a current number — don't assume.

---

## 9. Repo hygiene / things that should not be committed

- Untracked today: `.claude/settings.local.json` and `.tmp/` (created by this report's test runs — safe to delete).
- Root binaries `docs.zip` (≈52 MB), `T.E.-Project-Report-25-26.docx`, `VoiceStorefront_v2 (1).pptx`, `VoiceStorefront_v2 (2).pdf` are present on disk but ignored by git. Keep them out of git (D-17).
- `.env` contains a `GROQ_API_KEY` and model/cooldown settings. It is gitignored. **Never commit or echo it.**
- `opencode.json` is local model-router config; D-15 says remove it from the repo. Currently untracked-ish at root — confirm before committing.
- `temp_fresh/` is a Flutter scaffold scratch copy — not project source.

---

## 10. Recommended priorities (highest leverage first)

1. **Fix the NLP shop-name regression (§4)** and re-measure the gold set; update `docs/results.md` with the honest numbers. This is the only currently failing test.
2. **Decide the `common-utils` vs `common_utils` package naming** (Person D flagged it; there are both folders and an `egg-info`). Pick one so imports are stable for everyone.
3. **Verify the publish QA gate is real** (not a stub returning `True`) and run one live S3 smoke test on a dev bucket by a human.
4. **Run a real-browser QA pass** (`playwright install chromium` + `npm install axe-core`) on `fixture-good.html`/`fixture-bad.html` and record actual violations — this is the "does QA actually work" proof.
5. **Reconcile `docs/state.json`** with the consolidated tests, and make sure `scripts/verify_step.py --list` proofs match the current files.
6. **Confirm the Flutter app** calls QA and publish for real (not hardcoded zeros / no-op callbacks) before any demo.

---

## 11. Repro / quick commands

```powershell
# One-time per workspace: writable temp
New-Item -ItemType Directory -Force .tmp | Out-Null
$env:TEMP="F:\VoiceFront-Store\.tmp"; $env:TMP=$env:TEMP

# Root suites (contract/e2e/security/layout)
python -m pytest tests -q

# Each service must run from its own directory (module name "core" collides)
cd services\qa-service;      python -m pytest tests -q
cd services\nlp-service;     python -m pytest tests -q
cd services\asr-service;     python -m pytest tests -q
cd services\publish-service; python -m pytest tests -q
cd services\layout-service;  python -m pytest tests -q

# Per-service install
pip install -e packages
pip install -r services\<name>\requirements.txt -r requirements-dev.txt

# Run a service
python -m uvicorn services.nlp-service.main:app --port 8002

# Proof registry
python scripts/verify_step.py --list
python scripts/check_invariants.py --list
```

Environment variables (see `.env` / `docs/procedure/environment.md`): `GROQ_API_KEY`, `GROQ_MODEL`, `GROQ_ASR_MODEL`, `PUBLISH_S3_BUCKET`, `PUBLISH_CLOUDFRONT_DIST_ID`, `PUBLISH_AWS_REGION`, `INTERNAL_API_KEY`, `ASR_MODE`, `ALLOWED_ORIGINS`. Without a key, services fall back deterministically and report `"mode": "fallback"` in `/health`.

---

## 12. Quick reference

| Item | Value |
|---|---|
| Branch / latest commit | `main` / `e8a586b` |
| Services / ports | asr 8001, nlp 8002, layout 8003, qa 8004, publish 8005 |
| Schema SSOT | `packages/schemas/entity_types.py` |
| Shared Groq client | `packages/common_utils/groq_client.py` |
| Constraint rules | `data/constraint-rules/` (18) |
| Gold prompts | `data/seed/storefront_specs/gold/prompts.json` (10) |
| QA fixtures | `data/seed/rendered_bundles/fixture-{good,bad}.html` |
| CI | `.github/workflows/ci.yml` |
| Infra | `infra/docker/docker-compose.dev.yml`, `infra/terraform/s3_cloudfront.tf` |
| Audit grade (2026-10-18) | C+ ≈ 69% |
| Test status today | 175 pass / 1 fail / 1 skip |

> If you are "sol 6.2" reading this: start with §1, then §3–§5, then read `docs/INVARIANTS.md` and `docs/DECISIONS.md` before touching code. The one guaranteed-broken thing is §4. Do not trust `IMPLEMENTATION_COMPLETE.md` or `state.json` over a fresh run.
