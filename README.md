# API Gateway

FastAPI-based API Gateway for the Transcription Engine. Provides authentication, routing, and rate limiting.

## Features

- JWT-based authentication
- User registration and login
- Transcription management API
- Health checks and metrics
- OpenAPI documentation

## Quick Start

```bash
# Install dependencies
uv sync

# Run development server
uv run uvicorn src.api_gateway.main:app --reload

# Or with Docker
docker build -t api-gateway .
docker run -p 8000:8000 api-gateway
```

## API Endpoints

### Health
- `GET /health` - Health check
- `GET /ready` - Readiness probe
- `GET /live` - Liveness probe

### Authentication
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/register` - Register
- `POST /api/v1/auth/refresh` - Refresh token
- `POST /api/v1/auth/logout` - Logout

### Users
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update current user
- `GET /api/v1/users/me/settings` - Get user settings
- `PUT /api/v1/users/me/settings` - Update user settings

### Transcriptions
- `POST /api/v1/transcriptions/upload` - Upload audio
- `GET /api/v1/transcriptions` - List transcriptions
- `GET /api/v1/transcriptions/{id}` - Get transcription
- `DELETE /api/v1/transcriptions/{id}` - Delete transcription
- `GET /api/v1/transcriptions/{id}/status` - Get status
- `GET /api/v1/transcriptions/{id}/export/{format}` - Export

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql+asyncpg://...` |
| `REDIS_URL` | Redis connection string | `redis://localhost:6379/0` |
| `SECRET_KEY` | JWT secret key | `dev-secret-key...` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry | `30` |
| `ENVIRONMENT` | Environment name | `development` |

## Development

```bash
# Install dev dependencies
uv sync --extra dev

# Run tests
uv run pytest

# Run linting
uv run ruff check .

# Type checking
uv run mypy src/
```
