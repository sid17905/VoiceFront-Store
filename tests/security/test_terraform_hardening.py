"""SAR-09 static checks for private S3 + CloudFront OAC infrastructure."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TERRAFORM_DIR = ROOT / "infra" / "terraform"


def _read(name: str) -> str:
    return (TERRAFORM_DIR / name).read_text(encoding="utf-8")


def test_s3_bucket_blocks_all_public_access_and_enables_protection():
    source = _read("s3_cloudfront.tf")
    assert 'resource "aws_s3_bucket_public_access_block" "storefronts"' in source
    for setting in (
        "block_public_acls       = true",
        "block_public_policy     = true",
        "ignore_public_acls      = true",
        "restrict_public_buckets = true",
    ):
        assert setting in source
    assert 'status = "Enabled"' in source
    assert 'sse_algorithm = "AES256"' in source
    assert "noncurrent_days = 30" in source
    assert "acl " not in source


def test_cloudfront_uses_oac_and_allows_only_read_methods():
    source = _read("s3_cloudfront.tf")
    assert 'resource "aws_cloudfront_origin_access_control" "storefronts"' in source
    assert 'origin_access_control_origin_type = "s3"' in source
    assert 'signing_behavior                  = "always"' in source
    assert 'signing_protocol                  = "sigv4"' in source
    assert "origin_access_control_id = aws_cloudfront_origin_access_control.storefronts.id" in source
    assert 'viewer_protocol_policy = "redirect-to-https"' in source
    assert 'allowed_methods        = ["GET", "HEAD"]' in source
    assert 'cached_methods         = ["GET", "HEAD"]' in source
    assert "cloudfront_default_certificate = true" in source


def test_bucket_policy_is_limited_to_storefront_prefix_and_distribution():
    source = _read("s3_cloudfront.tf")
    assert 'identifiers = ["cloudfront.amazonaws.com"]' in source
    assert 'actions   = ["s3:GetObject"]' in source
    assert 'resources = ["${aws_s3_bucket.storefronts.arn}/storefronts/*"]' in source
    assert "values   = [aws_cloudfront_distribution.storefronts.arn]" in source
    assert 'Principal": "*"' not in source
    assert 'Principal = "*"' not in source


def test_terraform_outputs_supply_publish_environment_values():
    source = _read("s3_cloudfront.tf")
    assert 'output "bucket_name"' in source
    assert 'output "cloudfront_domain_name"' in source
    assert 'output "cloudfront_distribution_id"' in source
    assert "aws_s3_bucket.storefronts.bucket" in source
    assert "aws_cloudfront_distribution.storefronts.domain_name" in source
    assert "aws_cloudfront_distribution.storefronts.id" in source


def test_terraform_example_matches_variable_names_without_secrets():
    variables = _read("variables.tf")
    example = _read("terraform.tfvars.example")
    for variable in ("aws_region", "environment", "bucket_name"):
        assert f'variable "{variable}"' in variables
        assert f"{variable}" in example
    lowered = example.lower()
    for secret_name in ("secret", "password", "api_key", "token"):
        assert secret_name not in lowered
