"""User model."""
from datetime import datetime
from typing import Optional
from uuid import UUID

from api_gateway.database import Database


class User:
    """User database model."""
    
    def __init__(
        self,
        id: UUID,
        organization_id: Optional[UUID],
        email: str,
        password_hash: Optional[str],
        is_active: bool,
        is_admin: bool,
        settings: dict,
        created_at: datetime,
        updated_at: datetime,
    ):
        self.id = id
        self.organization_id = organization_id
        self.email = email
        self.password_hash = password_hash
        self.is_active = is_active
        self.is_admin = is_admin
        self.settings = settings
        self.created_at = created_at
        self.updated_at = updated_at
    
    @classmethod
    async def get_by_email(cls, db: Database, email: str) -> Optional["User"]:
        """Get user by email."""
        row = await db.fetchrow(
            "SELECT * FROM users WHERE email = $1",
            email
        )
        if row:
            return cls(**dict(row))
        return None
    
    @classmethod
    async def get_by_id(cls, db: Database, user_id: UUID) -> Optional["User"]:
        """Get user by ID."""
        row = await db.fetchrow(
            "SELECT * FROM users WHERE id = $1",
            user_id
        )
        if row:
            return cls(**dict(row))
        return None
    
    @classmethod
    async def create(
        cls,
        db: Database,
        email: str,
        password_hash: str,
        organization_id: Optional[UUID] = None,
    ) -> "User":
        """Create a new user."""
        row = await db.fetchrow(
            """
            INSERT INTO users (organization_id, email, password_hash)
            VALUES ($1, $2, $3)
            RETURNING *
            """,
            organization_id,
            email,
            password_hash,
        )
        return cls(**dict(row))
    
    async def update_settings(self, db: Database, settings: dict) -> None:
        """Update user settings."""
        await db.execute(
            "UPDATE users SET settings = $1, updated_at = NOW() WHERE id = $2",
            settings,
            self.id,
        )
        self.settings = settings
