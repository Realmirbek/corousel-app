from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import carousels, slides, generations, exports, assets
from app.services.storage import ensure_bucket

app = FastAPI(title="Carousel API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    try:
        ensure_bucket()
        print("✅ MinIO bucket ready")
    except Exception as e:
        print(f"⚠️ MinIO bucket error: {e}")

app.include_router(carousels.router)
app.include_router(slides.router)
app.include_router(generations.router)
app.include_router(exports.router)
app.include_router(assets.router)

@app.get("/health")
async def health():
    return {"status": "ok"}