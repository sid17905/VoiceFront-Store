"""S4 — the scrape endpoint must not become an SSRF proxy."""
from __future__ import annotations

import ipaddress
import socket
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PKG = ROOT / "packages"
if str(PKG) not in sys.path:
    sys.path.insert(0, str(PKG))

import common_utils.url_guard as url_guard  # noqa: E402
from common_utils.url_guard import UnsafeURL, assert_safe_url  # noqa: E402

BLOCKED = [
    "file:///etc/passwd",
    "gopher://example.com/",
    "ftp://example.com/",
    "http://127.0.0.1/",
    "http://localhost/",
    "http://10.0.0.1/",
    "http://192.168.1.1/",
    "http://169.254.169.254/latest/meta-data/",
    "http://[::1]/",
    "http://0.0.0.0/",
    "http://user:pass@example.com/",
    "http://example.com:22/",
    "http://example.com:8080/",
    "not-a-url",
    "",
]

def _resolve(host: str, port: int, *args, **kwargs):
    """Resolve only known test hosts/IP literals so this file stays offline."""
    addresses = {"example.com": "93.184.216.34", "localhost": "127.0.0.1"}
    try:
        address = addresses.get(host, host)
        ip = ipaddress.ip_address(address)
    except ValueError as exc:
        raise socket.gaierror(f"unexpected host in offline test: {host}") from exc
    family = socket.AF_INET6 if ip.version == 6 else socket.AF_INET
    return [(family, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", (str(ip), port))]


@pytest.fixture(autouse=True)
def _offline_dns(monkeypatch):
    monkeypatch.setattr(url_guard.socket, "getaddrinfo", _resolve)


@pytest.mark.parametrize("url", BLOCKED)
def test_blocked_urls(url):
    with pytest.raises(UnsafeURL):
        assert_safe_url(url)


def test_public_https_is_allowed():
    assert assert_safe_url("https://example.com/") == "https://example.com/"


def test_unresolvable_host_is_rejected(monkeypatch):
    def _fail(*args, **kwargs):
        raise socket.gaierror("offline")

    monkeypatch.setattr(url_guard.socket, "getaddrinfo", _fail)
    try:
        assert_safe_url("https://example.com/")
    except UnsafeURL:
        return
    raise AssertionError("unresolvable host must be rejected")
