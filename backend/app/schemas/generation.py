import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from app.models.generation import GenerationStatus

class GenerationCreate(BaseModel):
    carousel_id: uuid.UUID

class GenerationResponse(BaseModel):
    id: uuid.UUID
    carousel_id: uuid.UUID
    status: GenerationStatus
    tokens_used: Optional[int] = None
    error_message: Optional[str] = None
    created_at: datetime
    finished_at: Optional[datetime] = None

    class Config:
        from_attributes = True