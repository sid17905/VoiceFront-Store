# Blocker Log

## Known Baseline Blockers and Risks

| ID | Date opened | Owner | Severity | Blocker / finding | Impact | Next action | Target |
|---|---|---|---|---|---|---|---|
| B-001 | 2026-12-24 | Siddhesh | High | Working tree contains many modified/untracked source files; current tests reflect working tree, not clean commit `e8a586b` | Baseline and merge attribution are uncertain | Review/classify changes, agree release baseline and commit candidate with team | 2026-12-25 |
| B-002 | 2026-12-24 | Dhiren | High | RESOLVED 2026-12-24: Flutter toolchain, `flutter analyze`, widget tests and Android ARM64 debug Kotlin compilation were verified in the available environment | Client build/static/test evidence is no longer missing | Closed; retain command evidence for release | 2026-12-24 |
| B-003 | 2026-12-24 | Sarvesh | Medium | Playwright expects `chromium_headless_shell-1243`, while installed managed builds are 1208 and 1254; explicit Chrome channel works | Default `p.chromium.launch()` fails; browser E2E depends on `QA_CHROMIUM_CHANNEL=chrome` | Pin/install the Playwright-matched browser or standardize and document the approved channel/version | 2026-12-25 |
| B-004 | 2026-12-24 | Sarvesh | High | RESOLVED 2026-12-24: deterministic route policy aborts external requests and records them as findings without modifying fixtures; timeout no longer occurs | Offline QA/publish browser proof is green | Closed; regression coverage is in QA tests and browser E2E | 2026-12-24 |
| B-005 | 2026-12-24 | Aayush | Medium | UPDATED 2027-01-06: offline text/fallback harness and regression are complete, but no licensed real-audio clips or live Groq quota/key exist in the repository/environment | WER, live audio quality and live ASR/NLP comparisons cannot be claimed; deterministic fallback is measured | Supply at least 20 licensed/consented clips per locale and an approved Groq key/quota, then run the audio manifest evaluation and live benchmarks; otherwise sign off with the blocked-live note | 2027-01-06 |
| B-006 | 2026-12-24 | Sarvesh | Medium | Live S3/CloudFront smoke test requires human-approved credentials and infrastructure state | Publication is verified only with stubbed AWS until then | Prepare staging checklist; run human-approved smoke test and compare bytes | 2027-01-05 |
| B-007 | 2026-12-24 | Siddhesh | Medium | No holidays or availability were confirmed; 25 Dec and 1 Jan are planned as working dates | Team capacity or date coverage may change | Confirm availability; carry forward with preserved IDs if unavailable | 2026-12-25 |
| B-008 | 2026-12-24 | Siddhesh | Medium | Abstract includes deferred features absent from current code (IndicLID/IndicXlit, FAISS/CodeBERT, Postgres, Next.js, k-NN, Maps, 50 rules) | Scope ambiguity could cause false claims | Maintain explicit deferred list and request scope change before adding work | Ongoing |
| B-009 | 2027-01-06 | Aayush | Medium | Live voice rehearsal cannot be executed without licensed audio, live Groq credentials/quota, and completed SID-11/DHI-11 rehearsal inputs | AAY-12 live rehearsal evidence is blocked; deterministic simulator-to-NLP fallback and service regression are verified | Run rehearsal when B-005 inputs and SID-11/DHI-11 are available; record actual transcript/WER and rehearsal results | 2027-01-06 |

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
