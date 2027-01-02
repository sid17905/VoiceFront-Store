# Aayush Phase 6 evidence - service health and explicit unavailable responses (offline)

Branch: Aayush
Revision measured before this commit: 9389b17
Environment: Windows, Python 3.11; FastAPI TestClient in-process per service. asr/nlp/qa/publish used repository .venv; layout-service used system Python (jinja2 3.1.6) plus .venv site-packages. Playwright is not installed, so the qa-service import used a Playwright stub for the /health and error paths only.
Mode: offline; no live key, no Docker, no AWS, no Terraform

## Assignment delivered: service health and explicit unavailable responses

All five services expose GET /health returning status ok, service name, version and their service-specific fields, with X-Request-ID on the response. Measured in-process:

- asr-service (default, ASR_MODE unset, no GROQ_API_KEY): 200, status ok, version 2.0.0, mode "live", groq_api "simulator".
- asr-service (ASR_MODE=simulator): 200, mode "simulator", groq_api "simulator"; valid 0.2 s silent WAV returns 200 with mode "simulator", a transcript and the explicit synthetic warning; corrupt bytes return 400 ASR_UNSUPPORTED_FORMAT.
- asr-service (default live mode, no key): valid WAV returns 503 ASR_UPSTREAM_UNAVAILABLE, message "Transcription service is unavailable."; no transcript is fabricated.
- nlp-service: 200, status ok, version 2.0.0, groq_api "heuristic-fallback", model "openai/gpt-oss-120b".
- layout-service: 200, status ok, version 2.0.0, templates_available 6, components_available 84.
- qa-service: 200, status ok, version 2.0.0, rules_loaded 19.
- publish-service: 200, status ok, version 0.1.0.

Explicit unavailable and validation responses measured:

- nlp-service empty prompt: 400 EMPTY_PROMPT. Valid brief: 200, is_valid true, source fallback. Incomplete brief: 200, is_valid false, invalid_fields for shop_name and products.
- layout-service unknown category "toys": 422 REQUEST_VALIDATION_ERROR. Valid food spec: 200, template_id "food", X-Storefront-Version header present, 5016 characters of HTML.
- qa-service with neither version_id nor html: 400 QA_INVALID_REQUEST. Unknown version: 404 QA_VERSION_NOT_FOUND.
- publish-service unknown version: 404 PUBLISH_BUNDLE_NOT_FOUND. Existing bundle with QA_URL unset: 503 PUBLISH_QA_UNAVAILABLE. ENV=production with INTERNAL_API_KEY unset: 503 AUTH_NOT_CONFIGURED.
- Unknown route on every service: 404 with error_code NOT_FOUND; no stack trace or raw exception text.

## Independent review of STAB-22 to STAB-25

- STAB-22, STAB-23, STAB-24 and STAB-25 are owned by Sarvesh and Siddhesh. No STAB-22 to STAB-25 evidence exists in this branch, so there is nothing to review and no result is claimed.
- Container runtime is unavailable (B-014), AWS/Terraform CLIs are absent (B-016) and live S3/CloudFront credentials are not approved (B-006); staging readiness is not claimed.

## Handoff regression

- `python -m pytest services/nlp-service/tests -q` - exit 0, 72 passed in 1.49s.

## Failures, skips and limits

- No failures or skips in the in-process health and unavailable-response checks.
- Browser-based QA detection, Docker container runtime, AWS publishing and live staging were not exercised; those remain blocked under B-003, B-006, B-014, B-016 and B-018.

## Next eligible task

Phase 7 independent preparation: trace voice accuracy and input latency across E01 to E15 where inputs exist, recording blocked live journeys explicitly.

## Files changed

- `VoiceFront_Development_Plan/TRACKING/AAYUSH_PHASE_6_EVIDENCE_2027-01-02.md`
