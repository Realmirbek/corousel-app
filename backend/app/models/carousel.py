import uuid
import enum
from datetime import datetime
from sqlalchemy import String, Text, Integer, Boolean, DateTime, Float, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base

class CarouselStatus(str, enum.Enum):
    draft = "draft"
    generating = "generating"
    ready = "ready"
    failed = "failed"

class SourceType(str, enum.Enum):
    text = "text"
    video = "video"
    links = "links"

class Language(str, enum.Enum):
    RU = "RU"
    EN = "EN"
    FR = "FR"

class Template(str, enum.Enum):
    classic = "classic"
    bold = "bold"
    minimal = "minimal"

class Alignment(str, enum.Enum):
    left = "left"
    center = "center"
    right = "right"

class Carousel(Base):
    __tablename__ = "carousels"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[CarouselStatus] = mapped_column(SAEnum(CarouselStatus), default=CarouselStatus.draft)
    source_type: Mapped[SourceType] = mapped_column(SAEnum(SourceType))
    source_payload: Mapped[str | None] = mapped_column(Text, nullable=True)
    slides_count: Mapped[int] = mapped_column(Integer, default=8)
    language: Mapped[Language] = mapped_column(SAEnum(Language), default=Language.RU)
    style_hint: Mapped[str | None] = mapped_column(Text, nullable=True)
    template: Mapped[Template] = mapped_column(SAEnum(Template), default=Template.classic)
    bg_color: Mapped[str] = mapped_column(String(20), default="#ffffff")
    bg_image_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    bg_dim: Mapped[float] = mapped_column(Float, default=0.0)
    padding: Mapped[int] = mapped_column(Integer, default=60)
    alignment: Mapped[Alignment] = mapped_column(SAEnum(Alignment), default=Alignment.left)
    show_header: Mapped[bool] = mapped_column(Boolean, default=False)
    header_text: Mapped[str | None] = mapped_column(String(255), nullable=True)
    show_footer: Mapped[bool] = mapped_column(Boolean, default=True)
    footer_text: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    slides: Mapped[list["Slide"]] = relationship("Slide", back_populates="carousel", order_by="Slide.order", cascade="all, delete-orphan")
    generations: Mapped[list["Generation"]] = relationship("Generation", back_populates="carousel", cascade="all, delete-orphan")
    exports: Mapped[list["Export"]] = relationship("Export", back_populates="carousel", cascade="all, delete-orphan")