"""Configuration settings for API Gateway."""

from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # Application
    app_name: str = "Transcription Engine API"
    environment: str = "development"
    debug: bool = True
    
    # Database
    database_url: str = "postgresql+asyncpg://transcription:transcription@localhost:5432/transcription_engine"
    database_pool_size: int = 10
    database_max_overflow: int = 20
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    redis_pool_size: int = 10
    
    # Security
    secret_key: str = "dev-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    
    # CORS
    cors_origins: List[str] = ["*"]
    
    # Rate Limiting
    rate_limit_requests: int = 100
    rate_limit_window: int = 60  # seconds
    
    # Service URLs
    ingestion_service_url: str = "http://ingestion-service:8000"
    speaker_service_url: str = "http://speaker-service:8000"
    transcription_worker_url: str = "http://transcription-worker:8000"
    processing_service_url: str = "http://processing-service:8000"
    websocket_service_url: str = "http://websocket-service:8000"
    
    # Logging
    log_level: str = "INFO"
    json_logs: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
