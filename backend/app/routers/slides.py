import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.slide import Slide
from app.schemas.slide import SlideUpdate, SlideResponse

router = APIRouter(prefix="/carousels", tags=["slides"])

@router.get("/{carousel_id}/slides", response_model=list[SlideResponse])
async def get_slides(carousel_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Slide).where(Slide.carousel_id == carousel_id).order_by(Slide.order))
    return result.scalars().all()

@router.patch("/{carousel_id}/slides/{slide_id}", response_model=SlideResponse)
async def update_slide(carousel_id: uuid.UUID, slide_id: uuid.UUID, data: SlideUpdate, db: AsyncSession = Depends(get_db)):
    slide = await db.get(Slide, slide_id)
    if not slide or slide.carousel_id != carousel_id:
        raise HTTPException(status_code=404, detail="Slide not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(slide, key, value)
    await db.flush()
    await db.refresh(slide)
    return slide