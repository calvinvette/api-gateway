"""User management endpoints."""

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr

from api_gateway.routers.auth import get_current_user

router = APIRouter()


class UserResponse(BaseModel):
    """User response model."""
    id: UUID
    email: EmailStr
    organization_id: UUID | None
    is_active: bool
    is_admin: bool
    created_at: str


class UserUpdate(BaseModel):
    """User update request."""
    email: EmailStr | None = None
    settings: dict | None = None


class UserSettings(BaseModel):
    """User settings."""
    theme: str = "light"
    notifications_enabled: bool = True
    default_language: str = "en"


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user",
    description="Get details of the currently authenticated user",
)
async def get_me(current_user: Annotated[dict, Depends(get_current_user)]) -> UserResponse:
    """Get current user profile."""
    # TODO: Fetch from database
    return UserResponse(
        id=UUID(current_user["id"]),
        email=current_user["email"],
        organization_id=None,
        is_active=True,
        is_admin=False,
        created_at="2026-02-15T00:00:00Z",
    )


@router.put(
    "/me",
    response_model=UserResponse,
    summary="Update current user",
    description="Update current user profile",
)
async def update_me(
    user_update: UserUpdate,
    current_user: Annotated[dict, Depends(get_current_user)],
) -> UserResponse:
    """Update current user profile."""
    # TODO: Update in database
    return UserResponse(
        id=UUID(current_user["id"]),
        email=user_update.email or current_user["email"],
        organization_id=None,
        is_active=True,
        is_admin=False,
        created_at="2026-02-15T00:00:00Z",
    )


@router.get(
    "/me/settings",
    response_model=UserSettings,
    summary="Get user settings",
    description="Get current user settings",
)
async def get_user_settings(
    current_user: Annotated[dict, Depends(get_current_user)],
) -> UserSettings:
    """Get user settings."""
    # TODO: Fetch from database
    return UserSettings()


@router.put(
    "/me/settings",
    response_model=UserSettings,
    summary="Update user settings",
    description="Update current user settings",
)
async def update_settings(
    settings: UserSettings,
    current_user: Annotated[dict, Depends(get_current_user)],
) -> UserSettings:
    """Update user settings."""
    # TODO: Update in database
    return settings


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID",
    description="Get details of a specific user (admin only)",
)
async def get_user(
    user_id: UUID,
    current_user: Annotated[dict, Depends(get_current_user)],
) -> UserResponse:
    """Get user by ID."""
    # TODO: Check if admin
    # TODO: Fetch from database
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Not implemented",
    )


@router.get(
    "/",
    response_model=list[UserResponse],
    summary="List users",
    description="List all users in organization (admin only)",
)
async def list_users(
    current_user: Annotated[dict, Depends(get_current_user)],
    skip: int = 0,
    limit: int = 100,
) -> list[UserResponse]:
    """List users."""
    # TODO: Check if admin
    # TODO: Fetch from database
    return []
