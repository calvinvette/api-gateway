"""API Gateway for Transcription Engine.

This service provides:
- Authentication and authorization (JWT-based)
- Request routing to microservices
- Rate limiting
- Health checks and metrics
- API documentation (OpenAPI)
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

import structlog
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api_gateway.config import Settings, get_settings
from api_gateway.database import Database
from api_gateway.routers import auth, health, transcriptions, users

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """Application lifespan manager."""
    settings = get_settings()
    
    # Startup
    logger.info(
        "api_gateway.starting",
        environment=settings.environment,
        version="0.1.0",
    )
    
    # Initialize database connection
    app.state.db = Database(settings.database_url)
    await app.state.db.connect()
    
    logger.info("api_gateway.startup_complete")
    
    yield
    
    # Shutdown
    logger.info("api_gateway.shutting_down")
    await app.state.db.disconnect()
    logger.info("api_gateway.shutdown_complete")


def create_application() -> FastAPI:
    """Create and configure FastAPI application."""
    settings = get_settings()
    
    app = FastAPI(
        title="Transcription Engine API",
        description="API Gateway for audio transcription and speaker diarization",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )
    
    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.error(
            "unhandled_exception",
            error=str(exc),
            path=request.url.path,
        )
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )
    
    # Include routers
    app.include_router(health.router, tags=["Health"])
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
    app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
    app.include_router(
        transcriptions.router,
        prefix="/api/v1/transcriptions",
        tags=["Transcriptions"],
    )
    
    return app


app = create_application()


@app.get("/")
async def root() -> dict:
    """Root endpoint."""
    return {
        "service": "Transcription Engine API",
        "version": "0.1.0",
        "documentation": "/docs",
    }
