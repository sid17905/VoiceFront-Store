FROM mcr.microsoft.com/playwright/python:v1.47.0-jammy

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app:/app/packages
ENV PYTHONDONTWRITEBYTECODE=1 \
    QA_AXE_CORE_PATH=/opt/voicefront/node_modules/axe-core/axe.min.js

RUN apt-get update && apt-get install -y --no-install-recommends nodejs npm && \
    npm install --prefix /opt/voicefront axe-core@4.14.0 && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

COPY services/qa-service/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY packages /app/packages
COPY data /app/data
COPY services/qa-service /app/services/qa-service

RUN useradd --create-home --uid 10001 appuser && \
    mkdir -p /app/runtime/repaired /app/runtime/qa && chown -R appuser /app
USER appuser

WORKDIR /app/services/qa-service

EXPOSE 8004

HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://localhost:8004/health', timeout=3).status == 200 else 1)"

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8004"]
