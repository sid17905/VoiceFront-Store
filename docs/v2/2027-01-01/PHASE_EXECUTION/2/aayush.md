# Phase 2 · Aayush · Merchant information

[My phases](../../INDIVIDUAL_PLANS/aayush.md) · [Prerequisites](../../INTEGRATION/DEPENDENCY_TRACKER.md#phase-2) · [Progress](../../TRACKING/PROGRESS_TRACKER.md)

**Merchant input and language quality** · Review `services/asr-service and services/nlp-service` within the authorized scope.

Supply exact product associations and expected corrections.

## Independent preparation

Annotated transcripts and expected catalogs provide a starting point. Record the expected outcome before comparing with the integrated run. For an unavailable input, review the cases below with the previous approved sample and mark the dependent run blocked.

## Owned checks

- **STAB-03** · Requires STAB-02. Test ₹1,250 → 1250, Rs. 54,990 → 54990, ₹1,25,000 → 125000, ₹99.50 → 99.50, ₹१,२५० → 1250, ₹0 → 0, price on request → no invented amount. Include discounts, ranges, quantity pricing, spoken amounts and numerical product names.
- **STAB-04** · Requires STAB-03. Assert complete named product lists, count, currency and association. Cover overlapping matches, repeated products, distinct sizes, shared prices, corrections, missing amounts, specifications, durations and service charges.
- **STAB-05** · Requires STAB-04. Separate country codes, phone, WhatsApp, city, address, hours, overnight schedules and weekly closures. Missing information stays absent. Verify numbers never migrate between fields.
- **STAB-06** · Requires STAB-03–05. Mock swapped, invented and omitted facts, empty catalogs, unsupported categories, malformed JSON, partial corrections, timeout and quota responses. Preserve supported facts. Require structured issues for unresolved information and visible correction in Flutter.

## Handoff to Dhiren

Run `python -m pytest services/nlp-service/tests -q` from the repository root as a regression check. Attach phase-specific evidence separately. Include revision, mode, exact command or manual steps, actual output, failures, skips and the next eligible task. See [acceptance](../../PROJECT_DOCUMENTATION/ACCEPTANCE_CRITERIA.md).

**Shared exit** · Trace original input → transcript → spec → Flutter draft → visible HTML → JSON-LD → verified revision → published or stubbed bytes. Preserve each expected fact and its association at every applicable stage. Any fabricated amount or contact is a release blocker.
