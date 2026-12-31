# SAR-11 - Deployment Runbook and Staging Decision Evidence

- **Date:** 2026-12-31
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-11` - Deployment runbook, staging decision and carried QA/publish fixes

## Runbook: Service Topology

The source of truth for local runtime wiring is `infra/docker/docker-compose.dev.yml`. The service graph has five fixed services and ports:

| Service | Port | Health endpoint | Key runtime variables / mounts |
|---|---:|---|---|
| ASR | `8001` | `/health` | `GROQ_API_KEY`, `GROQ_ASR_MODEL`; `services/asr-service`, `packages` |
| NLP | `8002` | `/health` | `GROQ_API_KEY`, `GROQ_MODEL`; `services/nlp-service`, `packages` |
| Layout | `8003` | `/health` | `INTERNAL_API_KEY`, `LAYOUT_APPROVED_COMPONENTS`, `LAYOUT_BUNDLE_DIR=/app/runtime/generated`; generated-bundles volume |
| QA | `8004` | `/health` | `LAYOUT_BUNDLE_DIR=/app/runtime/generated`, `QA_REPAIRED_BUNDLE_DIR=/app/runtime/repaired`, `QA_HISTORY_PATH=/app/runtime/qa/history.db`; read-only generated bundle, writable repaired/history volumes |
| Publish | `8005` | `/health` | `QA_URL=http://qa-service:8004`, `PUBLISH_DOMAIN`, `PUBLISH_S3_BUCKET`, `PUBLISH_CLOUDFRONT_DIST_ID`, `PUBLISH_AWS_REGION`, `INTERNAL_API_KEY`; generated/repaired bundles are read-only |

## Runbook: Local Build, Start and Health

Run from the repository root. The current host has the Compose CLI, but no Docker daemon (`B-014`), so build/start commands are documented rather than claimed as executed.

```powershell
docker-compose -f infra/docker/docker-compose.dev.yml config --quiet
docker-compose -f infra/docker/docker-compose.dev.yml build
docker-compose -f infra/docker/docker-compose.dev.yml up -d
docker-compose -f infra/docker/docker-compose.dev.yml ps
```

Health checks:

```powershell
8001,8002,8003,8004,8005 | ForEach-Object {
  Invoke-WebRequest -UseBasicParsing "http://localhost:$_/health"
}
```

Stop without deleting named data volumes:

```powershell
docker-compose -f infra/docker/docker-compose.dev.yml down
```

Do not add `-v` for a normal rollback or restart; it removes generated, repaired, and QA-history volumes.

## Runbook: Terraform Plan-Only Workflow

1. Install Terraform `>= 1.5.0` and the AWS CLI on an approved operator host; configure an approved AWS role/credentials outside the repository.
2. Supply approved non-secret values in a local `tfvars` file or environment. Never put `INTERNAL_API_KEY`, `GROQ_API_KEY`, or AWS secret keys in tracked files.
3. Run only read-only validation/planning as an agent or CI job:

```powershell
terraform -chdir=infra/terraform init
terraform -chdir=infra/terraform fmt -check -recursive
terraform -chdir=infra/terraform validate
terraform -chdir=infra/terraform plan -var-file=terraform.tfvars.example -out=approved.tfplan
```

4. A human reviews the plan and performs `terraform apply approved.tfplan` outside this automation. Per `D-05`, an agent must never run `terraform apply`.
5. After the human-approved apply, capture outputs and map them to publish-service runtime configuration:

```powershell
terraform -chdir=infra/terraform output -raw bucket_name
terraform -chdir=infra/terraform output -raw cloudfront_distribution_id
terraform -chdir=infra/terraform output -raw cloudfront_domain_name
```

`bucket_name` maps to `PUBLISH_S3_BUCKET`; `cloudfront_distribution_id` maps to `PUBLISH_CLOUDFRONT_DIST_ID`; `cloudfront_domain_name` or an approved custom hostname maps to `PUBLISH_DOMAIN`; `aws_region` maps to `PUBLISH_AWS_REGION`. `INTERNAL_API_KEY` and AWS credentials must be injected from an approved secret/IAM process.

## Runbook: Staging Checklist

- [ ] Approved human confirms target AWS account, region, bucket name, environment, and whether a custom domain/ACM certificate is required.
- [ ] Terraform and AWS CLIs are available on the operator host; `fmt`, `validate`, and `plan` have recorded exits.
- [ ] Human reviews the plan and performs the only permitted `terraform apply`.
- [ ] Terraform outputs are captured and mapped to publish-service variables.
- [ ] Secret values are injected at runtime; no credentials or keys appear in Git, Compose, logs, or evidence.
- [ ] Docker daemon is available; `docker-compose ... config --quiet`, build, and all five health checks pass.
- [ ] Browser QA and versioned publish/repair E2E run with an approved browser channel and `RUN_BROWSER_PIPELINE=1`.
- [ ] Human-approved live smoke publishes one controlled bundle, compares uploaded bytes, checks the CloudFront URL, and confirms invalidation completion.
- [ ] S3 public-access blocks and OAC-only access are rechecked in the target account.

## Rollback Checklist

1. **Application code/images:** redeploy the last known-good image or Compose configuration; do not delete named volumes.
2. **Runtime configuration:** restore the previously approved `PUBLISH_*`, `QA_URL`, and auth values, restart publish only, and rerun health plus publish-gate checks.
3. **Data/volumes:** stop writers, back up/restore the generated-bundle, repaired-bundle, and QA-history volumes using the approved backup procedure; never delete fixtures.
4. **Published content:** use the bucket versioning history to restore the prior object version, then create a new CloudFront invalidation and wait for `Completed`.
5. **Infrastructure:** only a human may apply a reverted Terraform plan. Record the approved plan, state, and outputs before any rollback.
6. **Evidence:** append the incident, commands, measured exits, affected tasks, and any new blocker to `TRACKING/BLOCKER_LOG.md` and `TRACKING/CHANGE_LOG.md`.

## Measured SAR-11 Evidence

| Command | Result |
|---|---|
| `docker-compose -f infra/docker/docker-compose.dev.yml config --quiet` | exit `0`; Docker config-file warning only (`C:\Users\dhanr\.docker\config.json: Access is denied`) |
| `docker info` | exit `1`; no daemon at `npipe:////./pipe/docker_engine` (`B-014`) |
| `python -m pytest services/qa-service/tests -q` | `39 passed` |
| `python -m pytest services/publish-service/tests -q` | `35 passed` |
| `python scripts/check_invariants.py --rule schema-drift` | `PASS schema drift` |

## Staging Decision

**Staging is NOT READY / BLOCKED.** The runbook and configuration checklist are complete, but staging cannot be executed or claimed from this host because:

- `terraform` and `aws` CLIs are absent (`B-016`); Terraform `fmt`/`validate`/`plan` were not run and no apply is permitted by an agent.
- Docker daemon is unavailable (`B-014`), so Compose build/runtime was not smoke-tested.
- Human-approved AWS credentials, bucket/CloudFront state, and live smoke approval are unavailable (`B-006`).
- The checked-in Terraform uses the default CloudFront certificate and local state; custom-domain/ACM and shared backend setup require a human decision.
- The existing managed-Chromium mismatch (`B-003`) is worked around with system Chrome; the in-memory/forwarded-header limiter risk (`B-015`) remains an operational release risk.

No secret values are included in this runbook or its evidence. No live AWS action was performed.
