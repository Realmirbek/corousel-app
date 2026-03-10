import uuid
from fastapi import APIRouter, UploadFile, File
from app.services.storage import upload_bytes

router = APIRouter(prefix="/assets", tags=["assets"])

@router.post("/upload")
async def upload_asset(file: UploadFile = File(...)):
    data = await file.read()
    object_name = f"assets/{uuid.uuid4()}_{file.filename}"
    url = upload_bytes(data, object_name, file.content_type or "application/octet-stream")
    return {"url": url}