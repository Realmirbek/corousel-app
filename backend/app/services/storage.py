import boto3
from botocore.client import Config
from app.config import settings

def get_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=f"http://{settings.MINIO_ENDPOINT}",
        aws_access_key_id=settings.MINIO_ACCESS_KEY,
        aws_secret_access_key=settings.MINIO_SECRET_KEY,
        config=Config(signature_version="s3v4"),
        region_name="us-east-1",
    )

def ensure_bucket():
    s3 = get_s3_client()
    try:
        s3.head_bucket(Bucket=settings.MINIO_BUCKET)
    except Exception:
        s3.create_bucket(Bucket=settings.MINIO_BUCKET)

def upload_file(file_path: str, object_name: str, content_type: str = "application/octet-stream") -> str:
    s3 = get_s3_client()
    s3.upload_file(file_path, settings.MINIO_BUCKET, object_name, ExtraArgs={"ContentType": content_type})
    # Возвращаем публичный URL через localhost
    return f"http://localhost:9000/{settings.MINIO_BUCKET}/{object_name}"

def upload_bytes(data: bytes, object_name: str, content_type: str = "application/octet-stream") -> str:
    s3 = get_s3_client()
    import io
    s3.upload_fileobj(io.BytesIO(data), settings.MINIO_BUCKET, object_name, ExtraArgs={"ContentType": content_type})
    return f"http://localhost:9000/{settings.MINIO_BUCKET}/{object_name}"