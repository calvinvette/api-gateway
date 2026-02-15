# Multi-stage Dockerfile for API Gateway
FROM python:3.12-slim as base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Copy dependency files
COPY pyproject.toml .

# Install dependencies
RUN uv pip install --system -e .

# Development stage
FROM base as development
ENV ENVIRONMENT=development
ENV LOG_LEVEL=debug

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.api_gateway.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# Production stage
FROM base as production
ENV ENVIRONMENT=production
ENV LOG_LEVEL=info

COPY . .

# Run as non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

CMD ["uvicorn", "src.api_gateway.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
