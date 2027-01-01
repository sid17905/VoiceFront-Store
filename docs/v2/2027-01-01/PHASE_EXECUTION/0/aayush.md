# Phase 0 · Aayush · Carry-forward

[My phases](../../INDIVIDUAL_PLANS/aayush.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-0) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Merchant input and language quality** · Review `services/asr-service and services/nlp-service` within the authorized scope.

Reproduce BUG-001 to BUG-003 on the merged revision. Keep B-005 and B-017 open for live evidence.

## Independent preparation

Annotated transcripts and expected catalogs provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **AAY-03** · Requires SID-02, SID-03. Check model corrections, association and omitted items using BUG-003. Confirm structured issues.
- **AAY-04** · Requires AAY-03. Add multilingual and edge fixtures for incorrect or extra catalog facts. Freeze expected outputs independently.
- **AAY-05** · Requires AAY-02. Verify language hints, detected language, digit normalization, explicit simulator and unavailable upstream.
- **AAY-06** · Requires AAY-03, AAY-04. Correct BUG-001, 002 and 004 in fallback. Repeat gold, development and holdout checks.
- **AAY-07** · Requires AAY-05, AAY-06. Record licensed audio availability, actual text evaluation and per-mode counts. Flag B-005 if live runs unavailable.
- **AAY-08** · Requires AAY-05, AAY-06. Verify unsupported, corrupt, empty, oversized and timed-out requests. Distinguish live from fallback.
- **AAY-09** · Requires AAY-02, AAY-05. Verify transcript → spec → editable draft. Recheck with final AAY-06 behavior and Android evidence.
- **AAY-10** · Requires AAY-08, AAY-09. Record latency distributions, retry behavior, timeouts and unavailable paths.
- **AAY-11** · Requires AAY-08, AAY-09, AAY-10. Resolve carried ASR/NLP defects. Deliver measured evidence to the integration lead.
- **AAY-12** · Requires AAY-11, SID-11, DHI-11. Final voice and extraction regression plus rehearsal support.

## Handoff to Dhiren

Run `python -m pytest services/nlp-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Integrate outstanding client work, rerun dependent checks and record remaining external limits. See the dependency tracker.
