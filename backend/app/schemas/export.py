import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from app.models.export import ExportStatus

class ExportCreate(BaseModel):
    carousel_id: uuid.UUID

class ExportResponse(BaseModel):
    id: uuid.UUID
    carousel_id: uuid.UUID
    status: ExportStatus
    zip_url: Optional[str] = None
    created_at: datetime
    finished_at: Optional[datetime] = None

    class Config:
        from_attributes = True