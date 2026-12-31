# Terraform — VoiceFront Store

## What is provisioned here

| File | Resources |
|---|---|
| `main.tf` | AWS provider, version constraints |
| `variables.tf` | region, environment, bucket name |
| `s3_cloudfront.tf` | private S3 bucket, public-access block, versioning, SSE, lifecycle, CloudFront distribution, OAC, bucket policy scoped to `storefronts/*` |

The bucket is **private**. Objects are served only through CloudFront using an
Origin Access Control. There is no public bucket policy.

## What is deliberately NOT provisioned

`ec2.tf`, `rds.tf`, `elasticache.tf` and `networking.tf` were previously
checked in as **0-byte files**. They have been deleted: an empty file implies
infrastructure that does not exist. For semester 1:

- **Compute:** services run in Docker Compose locally. Production hosting is
  not part of this scope.
- **Database / Redis:** persistence is a SQLite file in `qa-service`
  (`core/history.py`). No RDS or ElastiCache is provisioned.
- **Networking:** no VPC, subnets or security groups are declared.

If those become necessary, add a file *with resources in it* and update this
table and `docs/PROJECT_REPORT_BE.md` §3.7 at the same time.

## Usage

```bash
cd infra/terraform
terraform init
terraform validate
terraform plan \
  -var="bucket_name=voicefront-storefronts-dev" \
  -var="environment=dev"
```

`terraform apply` is a **human action** (decision D-05). Do not run it from CI.

## Deployment Environment Checklist

Terraform outputs supply the non-secret publish-service configuration. Record
the measured values for the target environment; do not commit credentials or
secret values.

| Service variable | Source | Requirement |
|---|---|---|
| `PUBLISH_AWS_REGION` | Terraform `aws_region` | Must match the provisioned bucket/CloudFront region; default `ap-south-1`. |
| `PUBLISH_S3_BUCKET` | `terraform output bucket_name` | Exact bucket name from the approved environment. |
| `PUBLISH_CLOUDFRONT_DIST_ID` | `terraform output cloudfront_distribution_id` | Distribution ID used for invalidation. |
| `PUBLISH_DOMAIN` | `terraform output cloudfront_domain_name` or approved custom domain | Hostname only; the publish service constructs `https://{domain}/storefronts/{version_id}/index.html`. |
| `INTERNAL_API_KEY` | Approved secret injection/IAM process | Required by publish-service authentication; never store in Terraform variables or tracked files. |
| AWS credentials | Approved IAM role or environment injection | Publish-service needs scoped S3 write and CloudFront invalidation permissions; never commit credentials. |

Custom-domain deployment requires an ACM certificate in `us-east-1`, DNS
configuration, and an explicit `aliases`/`viewer_certificate` Terraform change.
The checked-in configuration intentionally uses the default CloudFront domain.
The operator must review the plan and approve `terraform apply` separately.

## State

No remote backend is configured. State is local. Before a shared or production
run, add an S3 backend with locking and record the bucket here.

## Custom domain (not done)

`viewer_certificate` uses the default `*.cloudfront.net` certificate. A custom
domain requires an ACM certificate **in us-east-1**, a DNS record, and
`aliases` on the distribution. Record the certificate ARN here when it exists.
