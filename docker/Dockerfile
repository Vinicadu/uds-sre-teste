# ---------- Build stage ----------
FROM python:3.12-slim AS builder

WORKDIR /app

RUN pip install --no-cache-dir flask

COPY app.py .

# ---------- Runtime stage ----------
FROM python:3.12-slim

WORKDIR /app

RUN useradd -m appuser

COPY --from=builder /usr/local/lib/python3.12 /usr/local/lib/python3.12
COPY --from=builder /usr/local/bin /usr/local/bin
COPY app.py .

USER appuser

ENV PORT=8080

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')"

CMD ["python", "app.py"]
