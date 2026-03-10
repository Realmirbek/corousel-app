import uuid
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db, AsyncSessionLocal
from app.models.carousel import Carousel, CarouselStatus
from app.models.generation import Generation, GenerationStatus
from app.models.slide import Slide
from app.schemas.generation import GenerationCreate, GenerationResponse
from app.services.llm_service import generate_slides

router = APIRouter(prefix="/generations", tags=["generations"])

async def run_generation(generation_id: uuid.UUID, carousel_id: uuid.UUID):
    async with AsyncSessionLocal() as db:
        try:
            generation = await db.get(Generation, generation_id)
            carousel = await db.get(Carousel, carousel_id)

            generation.status = GenerationStatus.running
            carousel.status = CarouselStatus.generating
            await db.commit()

            result = generate_slides(
                source_text=carousel.source_payload or "",
                slides_count=carousel.slides_count,
                language=carousel.language,
                style_hint=carousel.style_hint or "",
            )

            for s in result["slides"]:
                slide = Slide(
                    carousel_id=carousel_id,
                    order=s["order"],
                    title=s.get("title"),
                    body=s.get("body"),
                    footer_cta=s.get("footer_cta"),
                )
                db.add(slide)

            generation.status = GenerationStatus.done
            generation.tokens_used = result["tokens_used"]
            generation.finished_at = datetime.utcnow()
            carousel.status = CarouselStatus.ready
            await db.commit()

        except Exception as e:
            generation.status = GenerationStatus.failed
            generation.error_message = str(e)
            carousel.status = CarouselStatus.failed
            await db.commit()

@router.post("", response_model=GenerationResponse)
async def create_generation(data: GenerationCreate, background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db)):
    carousel = await db.get(Carousel, data.carousel_id)
    if not carousel:
        raise HTTPException(status_code=404, detail="Carousel not found")

    generation = Generation(carousel_id=data.carousel_id)
    db.add(generation)
    await db.flush()
    await db.refresh(generation)

    background_tasks.add_task(run_generation, generation.id, data.carousel_id)
    return generation

@router.get("/{generation_id}", response_model=GenerationResponse)
async def get_generation(generation_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    generation = await db.get(Generation, generation_id)
    if not generation:
        raise HTTPException(status_code=404, detail="Generation not found")
    return generation