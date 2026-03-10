import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.carousel import Carousel
from app.schemas.carousel import CarouselCreate, CarouselUpdate, CarouselDesignUpdate, CarouselResponse

router = APIRouter(prefix="/carousels", tags=["carousels"])

@router.get("", response_model=list[CarouselResponse])
async def list_carousels(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Carousel).order_by(Carousel.created_at.desc()))
    return result.scalars().all()

@router.post("", response_model=CarouselResponse)
async def create_carousel(data: CarouselCreate, db: AsyncSession = Depends(get_db)):
    carousel = Carousel(**data.model_dump())
    db.add(carousel)
    await db.flush()
    await db.refresh(carousel)
    return carousel

@router.get("/{carousel_id}", response_model=CarouselResponse)
async def get_carousel(carousel_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    carousel = await db.get(Carousel, carousel_id)
    if not carousel:
        raise HTTPException(status_code=404, detail="Carousel not found")
    return carousel

@router.patch("/{carousel_id}", response_model=CarouselResponse)
async def update_carousel(carousel_id: uuid.UUID, data: CarouselUpdate, db: AsyncSession = Depends(get_db)):
    carousel = await db.get(Carousel, carousel_id)
    if not carousel:
        raise HTTPException(status_code=404, detail="Carousel not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(carousel, key, value)
    await db.flush()
    await db.refresh(carousel)
    return carousel

@router.patch("/{carousel_id}/design", response_model=CarouselResponse)
async def update_design(carousel_id: uuid.UUID, data: CarouselDesignUpdate, db: AsyncSession = Depends(get_db)):
    carousel = await db.get(Carousel, carousel_id)
    if not carousel:
        raise HTTPException(status_code=404, detail="Carousel not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(carousel, key, value)
    await db.flush()
    await db.refresh(carousel)
    return carousel

@router.delete("/{carousel_id}")
async def delete_carousel(carousel_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    carousel = await db.get(Carousel, carousel_id)
    if not carousel:
        raise HTTPException(status_code=404, detail="Carousel not found")
    await db.delete(carousel)
    return {"ok": True}