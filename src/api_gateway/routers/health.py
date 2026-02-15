"""Health check endpoints."""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel

from api_gateway.config import Settings, get_settings

router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    version: str
    environment: str


@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Health check",
    description="Check if the API is healthy and responding",
)
async def health_check(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        environment=settings.environment,
    )


@router.get(
    "/ready",
    status_code=status.HTTP_200_OK,
    summary="Readiness check",
    description="Check if the API is ready to accept traffic",
)
async def readiness_check() -> dict:
    """Readiness probe for Kubernetes."""
    # TODO: Check database connectivity
    # TODO: Check Redis connectivity
    return {"status": "ready"}


@router.get(
    "/live",
    status_code=status.HTTP_200_OK,
    summary="Liveness check",
    description="Check if the API is alive",
)
async def liveness_check() -> dict:
    """Liveness probe for Kubernetes."""
    return {"status": "alive"}
