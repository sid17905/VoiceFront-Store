# SAR-01 — QA/Publish Baseline and Browser Dependency Diagnosis

- **Date:** 2026-12-24
- **Owner:** Sarvesh
- **Task:** `SAR-01` — QA/publish baseline and browser dependency diagnosis
- **Branch / baseline:** `Sarvesh` at `e8a586b`
- **Scope:** Baseline evidence and browser dependency diagnosis only; fixture execution and publish-gate repairs remain `SAR-02`.

## Environment

- Isolated environment: `.venv` created with Python `3.12.13`.
- Python packages installed from `packages/pyproject.toml`, `services/qa-service/requirements.txt`, `services/publish-service/requirements.txt`, and root `requirements-dev.txt`.
- Root `requirements-dev.txt` was required because `services/qa-service/core/repair_engine.py:26` imports `bs4`, which is absent from `services/qa-service/requirements.txt`.
- Playwright managed Chromium expected at `C:\Users\dhanr\AppData\Local\ms-playwright\chromium-1134\chrome-win\chrome.exe` is absent.
- System Google Chrome exists at `C:\Program Files\Google\Chrome\Application\chrome.exe`; Playwright `channel="chrome"` launched it successfully with version `159.0.8154.113`.
- Local axe-core asset `services/qa-service/node_modules/axe-core/axe.min.js` is absent.
- `tests/e2e/test_versioned_publish.py` is absent from the repository.

## Baseline Test Results

| Stage | Command | Result |
|---|---|---|
| QA before dev dependencies | `..\..\.venv\Scripts\python.exe -m pytest tests -q` from `services/qa-service` | Failed collection: `ModuleNotFoundError: No module named 'bs4'` in `tests/unit/test_stub_engines.py` |
| QA after `requirements-dev.txt` | same command | `23 passed` |
| Publish baseline | same command from `services/publish-service` | `13 passed` |
| QA after `SAR-01` channel support/tests | same QA command | `26 passed` |
| Publish after `SAR-01` | same publish command | `13 passed` |

The current publish suite contains 13 tests (`6` in `test_prefix_isolation.py`, `7` in `test_s3_uploader.py`). This differs from the earlier "Publish: 16 passed" note in `CHANGE_LOG.md`; the current tree provides no evidence for the prior count.

## Browser and Axe Diagnostics

- Playwright managed browser launch failed with the missing executable path above.
- Playwright `channel="chrome"` launch succeeded, verifying that the locally installed Chrome channel is usable.
- Before this task, `detect_violations()` called `p.chromium.launch()` directly and ignored `QA_CHROMIUM_CHANNEL`.
- `CHROMIUM_CHANNEL_ENV` and `_chromium_launch_kwargs()` were added in `services/qa-service/core/detect_engine.py:44` and `:235`; `detect_violations()` now launches with `**_chromium_launch_kwargs()` at line 268.
- Unset or blank `QA_CHROMIUM_CHANNEL` preserves managed Chromium behavior; an unavailable or invalid channel is surfaced as `QA_DETECT_PIPELINE_FAILURE`, with no silent fallback.
- Unit coverage was added at `services/qa-service/tests/unit/test_detect_engine.py:107`, `:121`, and `:135`.
- `QA_CHROMIUM_CHANNEL` is documented in `services/qa-service/.env.example`.
- Real `detect_violations()` execution with `QA_CHROMIUM_CHANNEL=chrome` launched Chrome and then failed closed with `QA_AXE_CORE_MISSING` at `services/qa-service/node_modules/axe-core/axe.min.js`.
- The same real path against `data/seed/rendered_bundles/fixture-bad.html` completed `page.set_content(..., wait_until="load")` in today's run and reached `QA_AXE_CORE_MISSING`; the documented offline external-image timeout did not reproduce in this run and must not be treated as a pass. B-004 remains open for deterministic fixture handling.

## Failure Classification

### Product / repository issues

- Missing local axe-core asset blocks real detection after browser startup.
- Incomplete QA dependency manifest (`bs4` absent from service requirements).
- Missing versioned publish/repair E2E test file.
- `QA_CHROMIUM_CHANNEL` was documented by the plan but previously unimplemented; now implemented.

### Environment prerequisites

- Playwright managed Chromium is not installed; use `QA_CHROMIUM_CHANNEL=chrome` with system Chrome or install the managed browser.
- Network access was unavailable inside the normal sandbox while installing Python packages; dependency installation required approved network access.

## Validation Commands

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
..\..\.venv\Scripts\python.exe -m pytest tests -q
```

Run from `services/qa-service`: `26 passed`.

Run from `services/publish-service`: `13 passed`.

## Open Blockers

- `B-003`: Playwright managed Chromium absent; channel workaround verified.
- `B-004`: Offline external-resource fixture timeout historically observed; not reproduced in this run, remains open for `SAR-02`.
- `B-009`: Local axe-core asset absent.
- `B-010`: QA service requirements omit `beautifulsoup4`.
- `B-011`: `tests/e2e/test_versioned_publish.py` missing.

## Integration note — main (2026-12-26)

This baseline was captured on the `Sarvesh` branch at `e8a586b`. Its branch-local blockers are resolved on `main`, measured on 2026-12-26:

- `B-009`: `services/qa-service/node_modules/axe-core/axe.min.js` is present.
- `B-010`: `services/qa-service/requirements.txt` includes `beautifulsoup4>=4.12`.
- `B-011`: `tests/e2e/test_versioned_publish.py` is present.
- `B-004`: resolved on `main` by the deterministic resource policy in `services/qa-service/core/detect_engine.py`.
- `B-003`: channel selection now uses `_chromium_launch_kwargs()`; system Chrome remains the documented workaround.
