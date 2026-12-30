"""
Per testing.md: unit tests mock I/O. boto3's S3/CloudFront clients are
patched here so these tests never touch real AWS -- that's what the Phase 1
"confirm a file uploads... against a dev bucket" checklist item is for
(person_d_qa_publish.md), done manually/once against a real dev bucket, not
on every test run.
"""

from unittest.mock import MagicMock, patch

import pytest

import core.s3_uploader as s3_uploader
from core.s3_uploader import (
    PublishResult,
    _storefront_key,
    invalidate_cloudfront,
    publish_storefront,
    upload_bundle,
)


def test_storefront_key_is_scoped_to_public_prefix():
    key = _storefront_key("abc-123")
    assert key == "storefronts/abc-123/index.html"
    assert key.startswith(s3_uploader.STOREFRONT_PREFIX + "/")


def test_upload_bundle_calls_put_object_with_expected_args():
    fake_client = MagicMock()
    with patch("core.s3_uploader._s3_client", return_value=fake_client):
        key = upload_bundle("<html>hi</html>", "version-1")

    assert key == "storefronts/version-1/index.html"
    fake_client.put_object.assert_called_once()
    _, kwargs = fake_client.put_object.call_args
    assert kwargs["Key"] == "storefronts/version-1/index.html"
    assert kwargs["ContentType"].startswith("text/html")
    assert b"hi" in kwargs["Body"]
    # No ACL should be set at the object level -- public read is a bucket-policy
    # concern scoped to STOREFRONT_PREFIX, per security.md.
    assert "ACL" not in kwargs


def test_upload_bundle_preserves_exact_audited_bytes():
    html = '<!doctype html><html lang="hi"><body>चाय ₹20</body></html>'
    fake_client = MagicMock()
    with patch("core.s3_uploader._s3_client", return_value=fake_client):
        upload_bundle(html, "exact-bytes")

    kwargs = fake_client.put_object.call_args.kwargs
    assert kwargs["Body"] == html.encode("utf-8")


def test_upload_bundle_raises_publish_error_on_client_error():
    from botocore.exceptions import ClientError

    fake_client = MagicMock()
    fake_client.put_object.side_effect = ClientError(
        {"Error": {"Code": "AccessDenied", "Message": "nope"}}, "PutObject"
    )
    with patch("core.s3_uploader._s3_client", return_value=fake_client):
        with pytest.raises(Exception) as exc_info:
            upload_bundle("<html></html>", "version-2")
    assert "PublishError" in exc_info.typename or hasattr(exc_info.value, "error_code")


def test_invalidate_cloudfront_requires_dist_id(monkeypatch):
    monkeypatch.setattr(s3_uploader, "CLOUDFRONT_DIST_ID", "")
    with pytest.raises(Exception):
        invalidate_cloudfront(["/storefronts/x/index.html"])


def test_invalidate_cloudfront_calls_create_invalidation(monkeypatch):
    monkeypatch.setattr(s3_uploader, "CLOUDFRONT_DIST_ID", "DIST123")
    fake_client = MagicMock()
    fake_client.create_invalidation.return_value = {"Invalidation": {"Id": "INV1"}}
    with patch("core.s3_uploader._cloudfront_client", return_value=fake_client):
        inv_id = invalidate_cloudfront(["/storefronts/x/index.html"])
    assert inv_id == "INV1"
    fake_client.create_invalidation.assert_called_once()


def test_publish_storefront_returns_live_url_only_after_invalidation_confirmed(monkeypatch):
    monkeypatch.setattr(s3_uploader, "CLOUDFRONT_DIST_ID", "DIST123")
    fake_s3 = MagicMock()
    fake_cf = MagicMock()
    fake_cf.create_invalidation.return_value = {"Invalidation": {"Id": "INV1"}}
    fake_cf.get_invalidation.return_value = {"Invalidation": {"Status": "Completed"}}

    with patch("core.s3_uploader._s3_client", return_value=fake_s3), \
         patch("core.s3_uploader._cloudfront_client", return_value=fake_cf):
        result = publish_storefront("<html></html>", "v1", "sharma-store", "voicestorefront.app")

    assert isinstance(result, PublishResult)
    assert result.live_url == "https://voicestorefront.app/storefronts/v1/index.html"
    assert result.published_at  # ISO timestamp set


def test_publish_storefront_fails_closed_if_invalidation_never_completes(monkeypatch):
    monkeypatch.setattr(s3_uploader, "CLOUDFRONT_DIST_ID", "DIST123")
    monkeypatch.setattr(s3_uploader, "_INVALIDATION_TIMEOUT_SEC", 0)  # don't actually wait in tests
    fake_s3 = MagicMock()
    fake_cf = MagicMock()
    fake_cf.create_invalidation.return_value = {"Invalidation": {"Id": "INV1"}}
    fake_cf.get_invalidation.return_value = {"Invalidation": {"Status": "InProgress"}}

    with patch("core.s3_uploader._s3_client", return_value=fake_s3), \
         patch("core.s3_uploader._cloudfront_client", return_value=fake_cf):
        with pytest.raises(s3_uploader.PublishError) as error:
            publish_storefront("<html></html>", "v2", "slug", "voicestorefront.app")
    assert error.value.error_code == "PUBLISH_S3_FAILED"
    assert error.value.status_code == 502


def test_publish_storefront_orders_upload_invalidation_and_poll(monkeypatch):
    monkeypatch.setattr(s3_uploader, "CLOUDFRONT_DIST_ID", "DIST123")
    calls = []
    fake_s3 = MagicMock()
    fake_cf = MagicMock()

    def put_object(**kwargs):
        calls.append(("upload", kwargs["Key"]))
        fake_cf.create_invalidation.side_effect = lambda **cf_kwargs: calls.append(
            ("invalidate", cf_kwargs["InvalidationBatch"]["Paths"]["Items"])
        ) or {"Invalidation": {"Id": "INV1"}}

    def get_invalidation(**kwargs):
        calls.append(("poll", kwargs["Id"]))
        return {"Invalidation": {"Status": "Completed"}}

    fake_s3.put_object.side_effect = put_object
    fake_cf.get_invalidation.side_effect = get_invalidation
    with patch("core.s3_uploader._s3_client", return_value=fake_s3), \
         patch("core.s3_uploader._cloudfront_client", return_value=fake_cf):
        result = publish_storefront("<html></html>", "ordered-version", "slug", "storefront.example.test")

    assert calls == [
        ("upload", "storefronts/ordered-version/index.html"),
        ("invalidate", ["/storefronts/ordered-version/index.html"]),
        ("poll", "INV1"),
    ]
    assert result.live_url == "https://storefront.example.test/storefronts/ordered-version/index.html"


def test_publish_storefront_rejects_invalid_live_host(monkeypatch):
    monkeypatch.setattr(s3_uploader, "CLOUDFRONT_DIST_ID", "DIST123")
    fake_s3 = MagicMock()
    fake_cf = MagicMock()
    fake_cf.create_invalidation.return_value = {"Invalidation": {"Id": "INV1"}}
    fake_cf.get_invalidation.return_value = {"Invalidation": {"Status": "Completed"}}

    with patch("core.s3_uploader._s3_client", return_value=fake_s3), \
         patch("core.s3_uploader._cloudfront_client", return_value=fake_cf):
        with pytest.raises(s3_uploader.PublishError) as error:
            publish_storefront("<html></html>", "v1", "slug", "evil.example\n")

    assert error.value.error_code == "PUBLISH_NOT_CONFIGURED"
    assert error.value.status_code == 503
    fake_s3.put_object.assert_not_called()


def test_wait_for_invalidation_wraps_cloudfront_client_error(monkeypatch):
    from botocore.exceptions import ClientError

    fake_cf = MagicMock()
    fake_cf.get_invalidation.side_effect = ClientError(
        {"Error": {"Code": "AccessDenied", "Message": "nope"}}, "GetInvalidation"
    )
    monkeypatch.setattr(s3_uploader, "_cloudfront_client", lambda: fake_cf)
    with pytest.raises(s3_uploader.PublishError) as error:
        s3_uploader.wait_for_invalidation("INV1", timeout_sec=5)
    assert error.value.error_code == "PUBLISH_S3_FAILED"
    assert error.value.status_code == 502


@pytest.mark.parametrize("report", [
    {"passed": "true", "critical_violations": 0},
    {"passed": True, "critical_violations": 1},
    {"passed": True},
])
def test_publish_rejects_malformed_qa_report(monkeypatch, report):
    import httpx

    from common_utils.exceptions import PublishError
    from routers.publish import _server_side_qa_passed_check

    monkeypatch.setenv("QA_URL", "http://qa.example.test")
    response = httpx.Response(
        200, json={"qa_report": report}, request=httpx.Request("POST", "http://qa.example.test/v1/qa/run"),
    )
    monkeypatch.setattr(httpx, "post", lambda *args, **kwargs: response)
    with pytest.raises(PublishError) as error:
        _server_side_qa_passed_check("<html></html>")
    assert error.value.status_code == 502


def test_publish_never_uploads_when_qa_fails_or_is_unavailable(monkeypatch):
    import httpx

    from common_utils.exceptions import PublishError
    from routers import publish as publish_router

    monkeypatch.setattr(publish_router, "load_bundle", lambda version_id: "<html>audited</html>")
    upload = MagicMock()
    monkeypatch.setattr(publish_router, "publish_storefront", upload)
    monkeypatch.setenv("PUBLISH_DOMAIN", "storefront.example.test")

    failed = httpx.Response(
        200,
        json={"qa_report": {"passed": False, "critical_violations": 1}},
        request=httpx.Request("POST", "http://qa.example.test/v1/qa/run"),
    )
    monkeypatch.setenv("QA_URL", "http://qa.example.test")
    monkeypatch.setattr(httpx, "post", lambda *args, **kwargs: failed)
    with pytest.raises(PublishError) as error:
        publish_router.publish(publish_router.PublishRequest(version_id="v1"), type("Req", (), {"headers": {}})())
    assert error.value.status_code == 409
    upload.assert_not_called()

    monkeypatch.setenv("QA_URL", "http://127.0.0.1:1")
    monkeypatch.setattr(httpx, "post", lambda *args, **kwargs: (_ for _ in ()).throw(httpx.ConnectError("offline")))
    with pytest.raises(PublishError) as error:
        publish_router.publish(publish_router.PublishRequest(version_id="v1"), type("Req", (), {"headers": {}})())
    assert error.value.status_code == 502
    upload.assert_not_called()


@pytest.mark.parametrize(
    ("domain", "bucket", "distribution", "region"),
    [
        (None, "bucket", "DIST", "ap-south-1"),
        ("invalid domain", "bucket", "DIST", "ap-south-1"),
        ("storefront.example.test", None, "DIST", "ap-south-1"),
        ("storefront.example.test", "bucket", None, "ap-south-1"),
        ("storefront.example.test", "bucket", "DIST", None),
        ("storefront.example.test", "bucket", "DIST", ""),
        ("storefront.example.test", "bucket", "DIST", "not-a-region"),
    ],
)
def test_publish_rejects_missing_or_invalid_configuration_before_upload(
    monkeypatch, domain, bucket, distribution, region
):
    import httpx

    from common_utils.exceptions import PublishError
    from routers import publish as publish_router

    monkeypatch.setattr(publish_router, "load_bundle", lambda version_id: "<html>audited</html>")
    upload = MagicMock()
    monkeypatch.setattr(publish_router, "publish_storefront", upload)
    monkeypatch.setenv("QA_URL", "http://qa.example.test")
    for name, value in (
        ("PUBLISH_DOMAIN", domain),
        ("PUBLISH_S3_BUCKET", bucket),
        ("PUBLISH_CLOUDFRONT_DIST_ID", distribution),
        ("PUBLISH_AWS_REGION", region),
    ):
        if value is None:
            monkeypatch.delenv(name, raising=False)
        else:
            monkeypatch.setenv(name, value)
    response = httpx.Response(
        200,
        json={"qa_report": {"passed": True, "critical_violations": 0}},
        request=httpx.Request("POST", "http://qa.example.test/v1/qa/run"),
    )
    monkeypatch.setattr(httpx, "post", lambda *args, **kwargs: response)

    with pytest.raises(PublishError) as error:
        publish_router.publish(
            publish_router.PublishRequest(version_id="v1"), type("Req", (), {"headers": {}})()
        )

    assert error.value.error_code == "PUBLISH_NOT_CONFIGURED"
    assert error.value.status_code == 503
    upload.assert_not_called()


def test_publish_rejects_unset_region_before_upload(monkeypatch):
    import httpx

    from common_utils.exceptions import PublishError
    from routers import publish as publish_router

    monkeypatch.setattr(publish_router, "load_bundle", lambda version_id: "<html>audited</html>")
    upload = MagicMock()
    monkeypatch.setattr(publish_router, "publish_storefront", upload)
    monkeypatch.setenv("QA_URL", "http://qa.example.test")
    monkeypatch.setenv("PUBLISH_DOMAIN", "storefront.example.test")
    monkeypatch.setenv("PUBLISH_S3_BUCKET", "bucket")
    monkeypatch.setenv("PUBLISH_CLOUDFRONT_DIST_ID", "DIST")
    monkeypatch.delenv("PUBLISH_AWS_REGION", raising=False)
    response = httpx.Response(
        200,
        json={"qa_report": {"passed": True, "critical_violations": 0}},
        request=httpx.Request("POST", "http://qa.example.test/v1/qa/run"),
    )
    monkeypatch.setattr(httpx, "post", lambda *args, **kwargs: response)

    with pytest.raises(PublishError) as error:
        publish_router.publish(
            publish_router.PublishRequest(version_id="v1"), type("Req", (), {"headers": {}})()
        )

    assert error.value.error_code == "PUBLISH_NOT_CONFIGURED"
    assert error.value.status_code == 503
    upload.assert_not_called()
