"""Speaker profile model."""
from datetime import datetime
from typing import Optional
from uuid import UUID

from api_gateway.database import Database


class SpeakerProfile:
    """Speaker profile database model."""
    
    def __init__(
        self,
        id: UUID,
        organization_id: UUID,
        user_id: Optional[UUID],
        speaker_name: str,
        speaker_type: str,
        voice_samples: list,
        metadata: dict,
        created_at: datetime,
        updated_at: datetime,
    ):
        self.id = id
        self.organization_id = organization_id
        self.user_id = user_id
        self.speaker_name = speaker_name
        self.speaker_type = speaker_type
        self.voice_samples = voice_samples
        self.metadata = metadata
        self.created_at = created_at
        self.updated_at = updated_at
    
    @classmethod
    async def create(
        cls,
        db: Database,
        organization_id: UUID,
        speaker_name: str,
        user_id: Optional[UUID] = None,
    ) -> "SpeakerProfile":
        """Create a new speaker profile."""
        row = await db.fetchrow(
            """
            INSERT INTO speaker_profiles (organization_id, user_id, speaker_name)
            VALUES ($1, $2, $3)
            RETURNING *
            """,
            organization_id,
            user_id,
            speaker_name,
        )
        return cls(**dict(row))
    
    @classmethod
    async def get_by_id(cls, db: Database, speaker_id: UUID) -> Optional["SpeakerProfile"]:
        """Get speaker by ID."""
        row = await db.fetchrow(
            "SELECT * FROM speaker_profiles WHERE id = $1",
            speaker_id
        )
        if row:
            return cls(**dict(row))
        return None
    
    @classmethod
    async def list_by_organization(
        cls,
        db: Database,
        organization_id: UUID,
        speaker_type: Optional[str] = None,
    ) -> list["SpeakerProfile"]:
        """List speakers in organization."""
        if speaker_type:
            rows = await db.fetch(
                "SELECT * FROM speaker_profiles WHERE organization_id = $1 AND speaker_type = $2",
                organization_id,
                speaker_type,
            )
        else:
            rows = await db.fetch(
                "SELECT * FROM speaker_profiles WHERE organization_id = $1",
                organization_id,
            )
        return [cls(**dict(row)) for row in rows]
