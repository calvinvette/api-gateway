"""Transcription model."""
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from api_gateway.database import Database


class Transcription:
    """Transcription database model."""
    
    def __init__(
        self,
        id: UUID,
        organization_id: UUID,
        user_id: UUID,
        status: str,
        source_type: str,
        original_filename: Optional[str],
        original_checksum: Optional[str],
        bronze_original_path: Optional[str],
        bronze_normalized_path: Optional[str],
        silver_path: Optional[str],
        gold_path: Optional[str],
        duration_ms: Optional[int],
        sample_rate: int,
        channels: int,
        error_message: Optional[str],
        metadata: dict,
        created_at: datetime,
        updated_at: datetime,
        completed_at: Optional[datetime],
    ):
        self.id = id
        self.organization_id = organization_id
        self.user_id = user_id
        self.status = status
        self.source_type = source_type
        self.original_filename = original_filename
        self.original_checksum = original_checksum
        self.bronze_original_path = bronze_original_path
        self.bronze_normalized_path = bronze_normalized_path
        self.silver_path = silver_path
        self.gold_path = gold_path
        self.duration_ms = duration_ms
        self.sample_rate = sample_rate
        self.channels = channels
        self.error_message = error_message
        self.metadata = metadata
        self.created_at = created_at
        self.updated_at = updated_at
        self.completed_at = completed_at
    
    @classmethod
    async def create(
        cls,
        db: Database,
        user_id: UUID,
        source_type: str,
        original_filename: Optional[str] = None,
        organization_id: Optional[UUID] = None,
        metadata: Optional[dict] = None,
    ) -> "Transcription":
        """Create a new transcription record."""
        row = await db.fetchrow(
            """
            INSERT INTO transcriptions 
                (organization_id, user_id, source_type, original_filename, status, metadata)
            VALUES ($1, $2, $3, $4, 'pending', $5)
            RETURNING *
            """,
            organization_id,
            user_id,
            source_type,
            original_filename,
            metadata or {},
        )
        return cls(**dict(row))
    
    @classmethod
    async def get_by_id(cls, db: Database, transcription_id: UUID) -> Optional["Transcription"]:
        """Get transcription by ID."""
        row = await db.fetchrow(
            "SELECT * FROM transcriptions WHERE id = $1",
            transcription_id
        )
        if row:
            return cls(**dict(row))
        return None
    
    @classmethod
    async def list_by_user(
        cls,
        db: Database,
        user_id: UUID,
        status: Optional[str] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> list["Transcription"]:
        """List transcriptions for a user."""
        if status:
            rows = await db.fetch(
                """
                SELECT * FROM transcriptions 
                WHERE user_id = $1 AND status = $2
                ORDER BY created_at DESC
                LIMIT $3 OFFSET $4
                """,
                user_id,
                status,
                limit,
                skip,
            )
        else:
            rows = await db.fetch(
                """
                SELECT * FROM transcriptions 
                WHERE user_id = $1
                ORDER BY created_at DESC
                LIMIT $2 OFFSET $3
                """,
                user_id,
                limit,
                skip,
            )
        return [cls(**dict(row)) for row in rows]
    
    async def update_status(self, db: Database, status: str, error_message: Optional[str] = None) -> None:
        """Update transcription status."""
        await db.execute(
            """
            UPDATE transcriptions 
            SET status = $1, error_message = $2, updated_at = NOW()
            WHERE id = $3
            """,
            status,
            error_message,
            self.id,
        )
        self.status = status
        self.error_message = error_message
    
    async def update_bronze_paths(
        self,
        db: Database,
        original_path: str,
        normalized_path: str,
        checksum: str,
    ) -> None:
        """Update bronze storage paths."""
        await db.execute(
            """
            UPDATE transcriptions 
            SET bronze_original_path = $1, bronze_normalized_path = $2, 
                original_checksum = $3, status = 'uploaded', updated_at = NOW()
            WHERE id = $4
            """,
            original_path,
            normalized_path,
            checksum,
            self.id,
        )
        self.bronze_original_path = original_path
        self.bronze_normalized_path = normalized_path
        self.original_checksum = checksum
    
    async def delete(self, db: Database) -> None:
        """Delete transcription."""
        await db.execute("DELETE FROM transcriptions WHERE id = $1", self.id)
