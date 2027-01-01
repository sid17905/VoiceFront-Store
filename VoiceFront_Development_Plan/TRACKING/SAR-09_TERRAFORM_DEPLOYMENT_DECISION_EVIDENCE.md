# SAR-09 - Terraform Plan and Deployment Configuration Decision Evidence

- **Date:** 2026-12-31
- **Owner:** Sarvesh
- **Branch:** `Sarvesh`
- **Task:** `SAR-09` - Terraform plan and deployment configuration decision

## Verified Scope

- Terraform resources: `infra/terraform/main.tf`, `infra/terraform/variables.tf`, `infra/terraform/s3_cloudfront.tf`
- Deployment guidance and example inputs: `infra/terraform/README.md`, `infra/terraform/terraform.tfvars.example`
- Static hardening regression: `tests/security/test_terraform_hardening.py`

## Measured Results

| Command | Result |
|---|---|
| `python -m pytest tests/security/test_terraform_hardening.py -q -p no:cacheprovider` | `5 passed in 0.02s`; exit `0` |
| `python -m pytest tests/security -q -p no:cacheprovider --basetemp .tmp/sar10-security -rs` | `89 passed, 1 skipped in 2.31s`; exit `0`; skip is the documented `B-014` Docker-daemon check |
| `terraform version` | `terraform: not found`; exit `127` |
| `aws --version` | `aws: not found`; exit `127` |
| `git diff --check` | exit `0` |

## Terraform Static Verification

- `infra/terraform/s3_cloudfront.tf:18-25` defines `aws_s3_bucket_public_access_block.storefronts` with all four public-access protections enabled.
- `infra/terraform/s3_cloudfront.tf:27-56` enables bucket versioning, AES256 default server-side encryption, and 30-day noncurrent-version expiration.
- `infra/terraform/s3_cloudfront.tf:62-68` configures `aws_cloudfront_origin_access_control.storefronts` for S3 with `signing_behavior = "always"` and `signing_protocol = "sigv4"`.
- `infra/terraform/s3_cloudfront.tf:70-118` configures the CloudFront distribution with HTTPS redirect and only `GET`/`HEAD` methods (`lines 85-87`). The checked-in configuration uses the default CloudFront certificate; a custom domain/ACM certificate is not configured (`lines 108-112`).
- `infra/terraform/s3_cloudfront.tf:120-144` grants only the CloudFront service principal `s3:GetObject` access under `storefronts/*`, constrained to the distribution ARN. No public wildcard principal is present.
- `infra/terraform/s3_cloudfront.tf:146-156` exposes `bucket_name`, `cloudfront_domain_name`, and `cloudfront_distribution_id` outputs.
- `infra/terraform/README.md` includes the deployment environment checklist mapping Terraform outputs to publish-service variables, the secret-injection boundary, custom-domain/ACM caveat, and the human-only `terraform apply` rule.

## Required Human Inputs

- AWS account credentials/role with permissions to create the S3 bucket, CloudFront distribution, OAC, and bucket policy.
- A globally unique approved `bucket_name`, `aws_region`, and `environment` value.
- Publish-service runtime values: `PUBLISH_AWS_REGION`, `PUBLISH_S3_BUCKET`, `PUBLISH_CLOUDFRONT_DIST_ID`, `PUBLISH_DOMAIN`, and `INTERNAL_API_KEY`.
- `INTERNAL_API_KEY` and AWS credentials must be injected from an approved secret/IAM process; no secret values are recorded in Terraform variables, Compose files, or evidence.
- If a custom domain is required, provide an ACM certificate in `us-east-1`, DNS configuration, and an explicitly reviewed Terraform change.
- Configure a shared remote Terraform backend before any shared or production run; the checked-in configuration uses local state.

## Limitations and Decision

- No `terraform apply` was executed by an agent, in accordance with `D-05`.
- `terraform fmt -check`, `terraform validate`, and `terraform plan` were not run because the Terraform CLI is absent on this host; this is recorded as `B-016`. The AWS CLI is also absent.
- The private S3/OAC configuration, inputs checklist, and human-approval requirement satisfy the executable SAR-09 acceptance criteria. Live plan/apply validation remains blocked by `B-016` and the human-approval boundary.
