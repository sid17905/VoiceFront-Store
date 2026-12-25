# Dependency Tracker

This tracker is generated from the same schedule/task source as the master plan.

## Dependency Rules

- A task may begin when upstream contracts/data are explicit; it need not wait for every upstream code change if the interface is frozen.
- Integration checkpoints are hard gates: a failure or missing evidence is carried forward, not hidden.
- If a delay changes an interface, affected tasks below must be updated with preserved task IDs and revised dates.

## Task-Level Dependencies

| Date | Task | Owner | Depends on | Primary handoff |
|---|---|---|---|---|
| 2026-12-24 | `SID-01` | Siddhesh | None; this is the first task. | SID-02 uses the baseline to audit contracts and integration boundaries |
| 2026-12-24 | `AAY-01` | Aayush | SID-01 | AAY-02 uses confirmed mode behavior |
| 2026-12-24 | `DHI-01` | Dhiren | SID-01 | DHI-02 verifies the text flow against the API contract |
| 2026-12-24 | `SAR-01` | Sarvesh | SID-01 | SAR-02 fixes deterministic fixture execution and verifies publish gate |
| 2026-12-25 | `SID-02` | Siddhesh | SID-01 | Dependencies hand off to SID-03, AAY-02 and DHI-02 |
| 2026-12-25 | `AAY-02` | Aayush | SID-02; AAY-01 | AAY-05 builds multilingual behavior on this contract |
| 2026-12-25 | `DHI-02` | Dhiren | SID-02; DHI-01 | DHI-03 starts localized layout work |
| 2026-12-25 | `SAR-02` | Sarvesh | SAR-01 | SAR-03 expands rule verification; SID-10 receives evidence |
| 2026-12-26 | `SID-03` | Siddhesh | SID-02 | Dhiren uses confirmed response shapes in DHI-02 and DHI-06 |
| 2026-12-26 | `AAY-03` | Aayush | SID-02; SID-03 | AAY-04 and AAY-06 extend tests and multilingual coverage |
| 2026-12-26 | `DHI-03` | Dhiren | DHI-01 | DHI-04 decides whether component mode is enabled and runs the matrix |
| 2026-12-26 | `SAR-03` | Sarvesh | SAR-02 | SAR-04 validates repair and byte-identical publish |
| 2026-12-28 | `SID-04` | Siddhesh | SID-01; SID-02 | Aayush, Dhiren and Sarvesh continue on the verified version contract |
| 2026-12-28 | `AAY-04` | Aayush | AAY-03 | AAY-06 uses fixtures for multilingual fallback checks |
| 2026-12-28 | `DHI-04` | Dhiren | DHI-03 | SAR-03 and SAR-07 use both rendering modes in QA |
| 2026-12-28 | `SAR-04` | Sarvesh | SAR-02; SID-04 | SAR-05 verifies SQLite history and publish configuration |
| 2026-12-29 | `SID-05` | Siddhesh | SID-02 | SAR-05 and DHI-08 use the verified auth behavior |
| 2026-12-29 | `AAY-05` | Aayush | AAY-02 | AAY-07 benchmarks the finalized fallback/live behavior |
| 2026-12-29 | `DHI-05` | Dhiren | AAY-02; AAY-05; DHI-02 | SID-09 records voice integration evidence |
| 2026-12-29 | `SAR-05` | Sarvesh | SAR-04; SID-06 | SAR-06 confirms prefix isolation and invalidation behavior |
| 2026-12-30 | `SID-06` | Siddhesh | SID-05 | DHI-07 and SAR-05 follow the documented storage boundaries |
| 2026-12-30 | `AAY-06` | Aayush | AAY-03; AAY-04 | AAY-08 measures final NLP behavior |
| 2026-12-30 | `DHI-06` | Dhiren | AAY-03; AAY-06; DHI-02 | DHI-07 verifies QA and version lifecycle UX |
| 2026-12-30 | `SAR-06` | Sarvesh | SAR-05 | SAR-07 executes live/stubbed publish evidence |
| 2026-12-31 | `SID-07` | Siddhesh | SID-04; SID-05 | Sarvesh uses evidence for SAR-07; Dhiren uses failure semantics in APP-10 |
| 2026-12-31 | `AAY-07` | Aayush | AAY-05; AAY-06 | SID-11 uses the output for release candidate metrics |
| 2026-12-31 | `DHI-07` | Dhiren | SID-04; SAR-04; DHI-02 | SAR-07 confirms backend side of the same flow |
| 2026-12-31 | `SAR-07` | Sarvesh | SAR-02; SAR-04; SAR-06; DHI-04 | SID-10 uses evidence for hardening; SAR-11 uses it for staging decision |
| 2027-01-01 | `SID-08` | Siddhesh | SID-05 | DHI-08 and SAR-11 use the verified workflow |
| 2027-01-01 | `AAY-08` | Aayush | AAY-05; AAY-06 | AAY-09 validates voice integration in the client |
| 2027-01-01 | `DHI-08` | Dhiren | SID-08; SID-05; DHI-02 | SID-09 and SAR-11 use configuration guidance |
| 2027-01-01 | `SAR-08` | Sarvesh | SID-04; SID-06 | SAR-09 validates Terraform and deployment configuration |
| 2027-01-02 | `SID-09` | Siddhesh | AAY-02; AAY-05; DHI-05 | Aayush and Dhiren resolve defects in AAY-10 and DHI-10 |
| 2027-01-02 | `AAY-09` | Aayush | AAY-02; AAY-05 | AAY-10 measures final latency and fallback path |
| 2027-01-02 | `DHI-09` | Dhiren | DHI-06; DHI-07 | DHI-11 includes defects in release-candidate fixes |
| 2027-01-02 | `SAR-09` | Sarvesh | SAR-06; SAR-08 | SAR-11 uses checklist in staging/runbook work |
| 2027-01-04 | `SID-10` | Siddhesh | SAR-02; SAR-04; SAR-07; DHI-07 | Unresolved items enter SID-11 and SAR-11 carry-forward |
| 2027-01-04 | `AAY-10` | Aayush | AAY-08; AAY-09 | SID-10 includes timing evidence in release checks |
| 2027-01-04 | `DHI-10` | Dhiren | DHI-05; DHI-07; SID-10 | DHI-11 finishes carried defects |
| 2027-01-04 | `SAR-10` | Sarvesh | SID-07; SID-09; SAR-07; DHI-07 | SAR-11 resolves carried QA/publish defects |
| 2027-01-05 | `SID-11` | Siddhesh | All D1-D10 tasks | All owners address carry-forward work before SID-12 |
| 2027-01-05 | `AAY-11` | Aayush | AAY-08; AAY-09; AAY-10 | AAY-12 performs final regression and rehearsal support |
| 2027-01-05 | `DHI-11` | Dhiren | DHI-08; DHI-09; DHI-10 | DHI-12 performs final client/layout rehearsal |
| 2027-01-05 | `SAR-11` | Sarvesh | SAR-08; SAR-09; SAR-10 | SAR-12 performs final QA and release sign-off support |
| 2027-01-06 | `SID-12` | Siddhesh | SID-11; AAY-11; DHI-11; SAR-11 | Handover to project team and guide |
| 2027-01-06 | `AAY-12` | Aayush | AAY-11; SID-11; DHI-11 | Siddhesh records the final sign-off decision |
| 2027-01-06 | `DHI-12` | Dhiren | DHI-11; SID-11; AAY-11; SAR-11 | Siddhesh records the final sign-off decision |
| 2027-01-06 | `SAR-12` | Sarvesh | SAR-11; SID-11; DHI-11; AAY-11 | Siddhesh records the final sign-off decision |

## Cross-Track Critical Path

1. `SID-01` baseline → `SID-02` contracts → Aayush/Dhiren/Sarvesh implementation.
2. `AAY-02` voice contract + `DHI-05` Android recording + `SID-09` integration evidence.
3. `AAY-03/AAY-06` extraction + `DHI-06` draft editing + `DHI-02` API wiring.
4. `SID-04` version lifecycle + `DHI-07` client QA/version flow + `SAR-04` repair/publish gate.
5. `SAR-02` deterministic browser setup + `SAR-07/SID-10` browser E2E.
6. `DHI-07` + `SID-08` + `SAR-06` → integrated preview/publish workflow.
7. All D1-D10 work → `SID-11` release candidate → `SID-12` final sign-off.

## Shared-File Coordination Matrix

| File/area | Primary owner | Other consumer | Coordination rule |
|---|---|---|---|
| `packages/schemas/**` | Siddhesh | All | Contract change only after API_CONTRACTS review |
| `packages/common_utils/**` | Siddhesh | All services | One merge owner; run all service suites |
| `services/asr-service/**`, `services/nlp-service/**` | Aayush | Siddhesh integration | Handoff for E2E; no client edits |
| `services/layout-service/**`, `voicefront/**` | Dhiren | Aayush voice contract, Siddhesh API | Service/API changes require handoff note |
| `services/qa-service/**`, `services/publish-service/**`, `infra/**` | Sarvesh | Siddhesh integration | Browser/AWS proof evidence to Siddhesh |
| `tests/e2e/**`, `.github/**` | Siddhesh | All | Integration Lead owns merge order and final proof |
