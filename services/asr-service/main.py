from __future__ import annotations

from core.whisper_engine import mode
from routers.transcribe import router as transcribe_router

try:
    from common_utils.security import SecurityMiddleware
except ImportError:  # pragma: no cover
    SecurityMiddleware = None  # type: ignore[assignment]

from common_utils.groq_client import is_configured
from common_utils.service_app import create_app


def _health_extra() -> dict:
    return {
        "mode": mode(),
        "groq_api": "live" if is_configured() else "simulator",
    }


app = create_app(
    "asr-service", "2.0.0", health_extra=_health_extra,
    security_middleware=SecurityMiddleware,
)
app.include_router(transcribe_router, prefix="/v1/asr", tags=["asr"])
