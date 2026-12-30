"""Shared security primitives: API keys, rate limiting and body caps.

Implemented once here so the five services cannot drift (invariant I-A5's
spirit applied to security). Deliberately dependency-free.

Limitations, stated rather than hidden:
- The rate limiter is per-process and in-memory. With N replicas the effective
  limit is N x the configured value. A shared store (Redis) is future work and
  is named as such in the report.
- `ENV=production` requires INTERNAL_API_KEY to be set; otherwise protected
  routes fail closed at request time.
"""
from __future__ import annotations

import hmac
import os
import threading
import time
import uuid
from collections import defaultdict

from fastapi import HTTPException, Request
from starlette.responses import JSONResponse

DEFAULT_LIMITS: dict[str, int] = {
    "/v1/asr/transcribe": 10,
    "/v1/nlp/extract": 30,
    "/v1/layout/generate": 60,
    "/v1/layout/scrape": 5,
    "/v1/qa/run": 10,
    "/v1/publish": 5,
}

DEFAULT_BODY_CAPS: dict[str, int] = {
    "/v1/asr/transcribe": 25 * 1024 * 1024,
    "/v1/nlp/extract": 64 * 1024,
    "/v1/layout/generate": 512 * 1024,
    "/v1/layout/scrape": 8 * 1024,
    "/v1/qa/run": 2 * 1024 * 1024,
    "/v1/publish": 8 * 1024,
}


def _client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def _response_request_id(request: Request) -> str:
    return request.headers.get("X-Request-ID", "").strip() or str(uuid.uuid4())[:8]


def _error_response(status_code: int, error_code: str, message: str, request: Request,
                    headers: dict[str, str] | None = None) -> JSONResponse:
    response_headers = {"X-Request-ID": _response_request_id(request)}
    if headers:
        response_headers.update(headers)
    return JSONResponse(
        status_code=status_code,
        content={"error_code": error_code, "message": message},
        headers=response_headers,
    )


class RateLimiter:
    """Fixed-window limiter keyed by (route, client ip)."""

    def __init__(self, limits: dict[str, int] | None = None, window_seconds: int = 60):
        self.limits = DEFAULT_LIMITS if limits is None else limits
        self.window = window_seconds
        self._hits: dict[tuple[str, str], list[float]] = defaultdict(list)
        self._lock = threading.Lock()

    def hit(self, path: str, ip: str, now: float | None = None) -> bool:
        """Record a hit. Returns False when the limit is exceeded."""
        limit = self.limits.get(path)
        if limit is None:
            return True
        now = time.monotonic() if now is None else now
        cutoff = now - self.window
        with self._lock:
            bucket = [t for t in self._hits[(path, ip)] if t > cutoff]
            if len(bucket) >= limit:
                self._hits[(path, ip)] = bucket
                return False
            bucket.append(now)
            self._hits[(path, ip)] = bucket
        return True


class SecurityMiddleware:
    """Apply a body cap and a rate limit to configured routes.

    This is a pure ASGI middleware so undeclared/chunked bodies can be capped
    without buffering the entire request in a BaseHTTPMiddleware wrapper.
    """

    def __init__(self, app, *, limits: dict[str, int] | None = None,
                 body_caps: dict[str, int] | None = None, window_seconds: int = 60):
        self.app = app
        self.limiter = RateLimiter(limits, window_seconds)
        self.body_caps = DEFAULT_BODY_CAPS if body_caps is None else body_caps

    async def _error(self, scope, receive, send, status_code: int, error_code: str,
                     message: str, request: Request, headers: dict[str, str] | None = None):
        response = _error_response(status_code, error_code, message, request, headers=headers)
        await response(scope, receive, send)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive)
        path = scope.get("path", "")
        cap = self.body_caps.get(path)
        declared_length: int | None = None
        if cap is not None:
            declared = request.headers.get("content-length")
            if declared is not None:
                try:
                    declared_length = int(declared)
                except ValueError:
                    await self._error(
                        scope, receive, send, 400, "INVALID_CONTENT_LENGTH",
                        "Content-Length is not a number", request,
                    )
                    return
                if declared_length < 0:
                    await self._error(
                        scope, receive, send, 400, "INVALID_CONTENT_LENGTH",
                        "Content-Length must not be negative", request,
                    )
                    return
                if declared_length > cap:
                    await self._error(
                        scope, receive, send, 413, "REQUEST_TOO_LARGE",
                        f"body exceeds {cap} bytes", request,
                    )
                    return

        if path in (self.limiter.limits or {}):
            if not self.limiter.hit(path, _client_ip(request)):
                await self._error(
                    scope, receive, send, 429, "RATE_LIMITED",
                    "too many requests; retry later", request,
                    headers={"Retry-After": str(self.limiter.window)},
                )
                return

        if cap is not None and declared_length is None:
            buffered = []
            total = 0
            while True:
                message = await receive()
                if message["type"] == "http.disconnect":
                    return
                if message["type"] != "http.request":
                    buffered.append(message)
                    break
                total += len(message.get("body", b""))
                if total > cap:
                    await self._error(
                        scope, receive, send, 413, "REQUEST_TOO_LARGE",
                        f"body exceeds {cap} bytes", request,
                    )
                    return
                buffered.append(message)
                if not message.get("more_body", False):
                    break

            async def replay_receive():
                if buffered:
                    return buffered.pop(0)
                return await receive()

            await self.app(scope, replay_receive, send)
            return

        await self.app(scope, receive, send)


def require_api_key(request: Request) -> None:
    """FastAPI dependency for protected routes (publish, scrape).

    - If INTERNAL_API_KEY is unset and ENV != production: allowed (dev).
    - If unset and ENV == production: 503, so a misconfigured deploy fails
      closed rather than exposing the route.
    """
    expected = os.getenv("INTERNAL_API_KEY", "").strip()
    if not expected:
        if os.getenv("ENV", "dev") == "production":
            raise HTTPException(status_code=503,
                                detail={"error_code": "AUTH_NOT_CONFIGURED",
                                        "message": "INTERNAL_API_KEY is not set"})
        return
    supplied = request.headers.get("x-api-key", "").encode("utf-8")
    if not hmac.compare_digest(supplied, expected.encode("utf-8")):
        raise HTTPException(status_code=401,
                            detail={"error_code": "UNAUTHORIZED",
                                    "message": "missing or invalid API key"})
