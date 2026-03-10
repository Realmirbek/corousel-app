import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from app.models.carousel import CarouselStatus, SourceType, Language, Template, Alignment

class CarouselCreate(BaseModel):
    title: str
    source_type: SourceType
    source_payload: Optional[str] = None
    slides_count: int = 8
    language: Language = Language.RU
    style_hint: Optional[str] = None

class CarouselUpdate(BaseModel):
    title: Optional[str] = None
    slides_count: Optional[int] = None
    language: Optional[Language] = None
    style_hint: Optional[str] = None

class CarouselDesignUpdate(BaseModel):
    template: Optional[Template] = None
    bg_color: Optional[str] = None
    bg_image_url: Optional[str] = None
    bg_dim: Optional[float] = None
    padding: Optional[int] = None
    alignment: Optional[Alignment] = None
    show_header: Optional[bool] = None
    header_text: Optional[str] = None
    show_footer: Optional[bool] = None
    footer_text: Optional[str] = None

class CarouselResponse(BaseModel):
    id: uuid.UUID
    title: str
    status: CarouselStatus
    source_type: SourceType
    slides_count: int
    language: Language
    template: Template
    bg_color: str
    bg_dim: float
    padding: int
    alignment: Alignment
    show_header: bool
    show_footer: bool
    header_text: Optional[str] = None
    footer_text: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True