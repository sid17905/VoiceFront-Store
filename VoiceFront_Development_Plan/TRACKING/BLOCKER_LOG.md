# Blocker Log

## Known Baseline Blockers and Risks

| ID | Date opened | Owner | Severity | Blocker / finding | Impact | Next action | Target |
|---|---|---|---|---|---|---|---|
| B-001 | 2026-12-24 | Siddhesh | High | Working tree contains many modified/untracked source files; current tests reflect working tree, not clean commit `e8a586b` | Baseline and merge attribution are uncertain | Review/classify changes, agree release baseline and commit candidate with team | 2026-12-25 |
| B-002 | 2026-12-24 | Dhiren | High | Flutter toolchain/analyze/test execution could not be verified in the investigation environment | Client build/static/test evidence is missing | Run `flutter --version`, `flutter analyze`, `flutter test` and Android build when toolchain is available | 2026-12-25 |
| B-003 | 2026-12-24 | Sarvesh | Medium | Default Playwright managed Chromium binary is absent; Chrome channel works for the localized matrix | Browser E2E depends on explicit browser configuration | Standardize `QA_CHROMIUM_CHANNEL` or install managed browser; record version | 2026-12-25 |
| B-004 | 2026-12-24 | Sarvesh | High | `fixture-bad.html` external image causes `page.set_content(..., wait_until="load")` timeout without network; QA returns 500 and publish returns 502 | Browser publish/repair E2E is not green offline | Implement deterministic external-resource handling without hiding broken-resource findings | 2026-12-25 |
| B-005 | 2026-12-24 | Aayush | Medium | No licensed real-audio clips and no live benchmark evidence in repository | WER and multilingual voice quality cannot be claimed | Build/run harness; request approved clips and Groq access; otherwise record blocked limitation | 2026-12-31 |
| B-006 | 2026-12-24 | Sarvesh | Medium | Live S3/CloudFront smoke test requires human-approved credentials and infrastructure state | Publication is verified only with stubbed AWS until then | Prepare staging checklist; run human-approved smoke test and compare bytes | 2027-01-05 |
| B-007 | 2026-12-24 | Siddhesh | Medium | No holidays or availability were confirmed; 25 Dec and 1 Jan are planned as working dates | Team capacity or date coverage may change | Confirm availability; carry forward with preserved IDs if unavailable | 2026-12-25 |
| B-008 | 2026-12-24 | Siddhesh | Medium | Abstract includes deferred features absent from current code (IndicLID/IndicXlit, FAISS/CodeBERT, Postgres, Next.js, k-NN, Maps, 50 rules) | Scope ambiguity could cause false claims | Maintain explicit deferred list and request scope change before adding work | Ongoing |
| B-009 | 2026-12-24 | Sarvesh | High | Local `services/qa-service/node_modules/axe-core/axe.min.js` is absent; offline QA run reaches browser launch and fails with `QA_AXE_CORE_MISSING` | Real browser QA and publish-gate verification cannot complete locally | Install/verify a pinned local axe-core asset or run in the container image and record how local developers obtain it | 2026-12-25 |
| B-010 | 2026-12-24 | Sarvesh | Medium | `beautifulsoup4` is absent from `services/qa-service/requirements.txt`; fresh QA test collection fails with `ModuleNotFoundError: bs4` unless root `requirements-dev.txt` is also installed | Service dependency manifests are incomplete; Docker runtime/auto-repair may lack `bs4` | Decide the owning manifest and include pinned `beautifulsoup4` where QA runtime and tests install dependencies | 2026-12-25 |
| B-011 | 2026-12-24 | Sarvesh | High | `tests/e2e/test_versioned_publish.py` does not exist although it is the required browser publish/repair validation entry point | Versioned publish and repair E2E cannot run; `SAR-07` and `SID-10` lack their browser proof file | Add the E2E test under `SAR-02`/`SAR-07` after deterministic fixture handling lands | 2026-12-25 |

## New Blocker Template

| Field | Value |
|---|---|
| Blocker ID | B-XXX |
| Date opened | YYYY-MM-DD |
| Owner | Name |
| Severity | Low / Medium / High / Critical |
| Task IDs affected | IDs |
| Finding and evidence | Command/log/file explanation |
| Impact and dependent owners | Impact |
| Mitigation attempted | What was tried |
| Next action | Concrete action |
| Target / review date | YYYY-MM-DD |
| Status | OPEN / WORKAROUND / RESOLVED / DEFERRED |

## Escalation Rules

- Critical blockers stop affected integration work and trigger a change-log entry the same day.
- A blocker affecting another track is communicated directly to that owner and recorded before end of day.
- A proof that fails twice for the same reason stops and becomes a blocker report; do not change the design silently.
- Resolved blockers retain their history and resolution evidence.
