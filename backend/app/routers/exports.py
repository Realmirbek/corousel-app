import uuid
import traceback
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db, AsyncSessionLocal
from app.models.export import Export, ExportStatus
from app.models.carousel import Carousel
from app.models.slide import Slide
from app.schemas.export import ExportCreate, ExportResponse
from app.services.export_service import export_carousel

router = APIRouter(prefix="/exports", tags=["exports"])

async def run_export(export_id: uuid.UUID, carousel_id: uuid.UUID):
    async with AsyncSessionLocal() as db:
        try:
            export = await db.get(Export, export_id)
            export.status = ExportStatus.running
            await db.commit()

            carousel = await db.get(Carousel, carousel_id)
            result = await db.execute(select(Slide).where(Slide.carousel_id == carousel_id).order_by(Slide.order))
            slides = result.scalars().all()

            zip_url = export_carousel(carousel, slides)

            export.status = ExportStatus.done
            export.zip_url = zip_url
            export.finished_at = datetime.utcnow()
            await db.commit()

        except Exception as e:
            print(f"EXPORT ERROR: {e}")
            print(traceback.format_exc())
            export = await db.get(Export, export_id)
            export.status = ExportStatus.failed
            await db.commit()

@router.post("", response_model=ExportResponse)
async def create_export(data: ExportCreate, background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db)):
    carousel = await db.get(Carousel, data.carousel_id)
    if not carousel:
        raise HTTPException(status_code=404, detail="Carousel not found")

    export = Export(carousel_id=data.carousel_id)
    db.add(export)
    await db.flush()
    await db.refresh(export)

    background_tasks.add_task(run_export, export.id, data.carousel_id)
    return export

@router.get("/{export_id}", response_model=ExportResponse)
async def get_export(export_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    export = await db.get(Export, export_id)
    if not export:
        raise HTTPException(status_code=404, detail="Export not found")
    return export