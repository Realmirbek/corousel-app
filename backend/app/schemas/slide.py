import uuid
from typing import Optional
from pydantic import BaseModel

class SlideUpdate(BaseModel):
    title: Optional[str] = None
    body: Optional[str] = None
    footer_cta: Optional[str] = None

class SlideResponse(BaseModel):
    id: uuid.UUID
    carousel_id: uuid.UUID
    order: int
    title: Optional[str] = None
    body: Optional[str] = None
    footer_cta: Optional[str] = None

    class Config:
        from_attributes = True