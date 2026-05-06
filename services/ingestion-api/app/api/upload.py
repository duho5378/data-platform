"""File Upload API Endpoints"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from typing import Optional
from datetime import datetime
import logging
import uuid
import os
import sys

# Ensure libs can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from libs.connectors.minio_client import MinIOClient
from ..config import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/upload", tags=["upload"])

minio_client = MinIOClient(
    endpoint=settings.minio_endpoint,
    access_key=settings.minio_access_key,
    secret_key=settings.minio_secret_key
)


@router.post("/file")
async def upload_file(
    file: UploadFile = File(...),
    bucket: Optional[str] = Form(None),
    idempotency_key: Optional[str] = Form(None)
):
    """
    Upload a file to storage (MinIO)
    
    Args:
        file: File to upload
        bucket: Target bucket name
        idempotency_key: Key to prevent duplicate uploads
        
    Returns:
        Upload result with file metadata
    """
    try:
        logger.info(f"Uploading file: {file.filename}")
        
        if not idempotency_key:
            idempotency_key = str(uuid.uuid4())
            
        target_bucket = bucket or settings.minio_bucket
        
        # Ensure bucket exists
        if not minio_client.client.bucket_exists(target_bucket):
            minio_client.client.make_bucket(target_bucket)
            
        # Generate partition path: dt=YYYY-MM-DD/hour=HH
        now = datetime.now()
        dt = now.strftime("%Y-%m-%d")
        hour = now.strftime("%H")
        partition_path = f"dt={dt}/hour={hour}"
        
        base_name, ext = os.path.splitext(file.filename)
        safe_filename = f"{base_name}_{idempotency_key}{ext}"
        object_name = f"{partition_path}/{safe_filename}"
        
        # Seek file to end to get size
        file.file.seek(0, os.SEEK_END)
        file_size = file.file.tell()
        file.file.seek(0)
        
        minio_client.client.put_object(
            target_bucket,
            object_name,
            file.file,
            length=file_size,
            content_type=file.content_type
        )
        logger.info(f"File uploaded: {target_bucket}/{object_name}")
        
        # Create metadata
        metadata = {
            "schema_version": "1.0",
            "idempotency_key": idempotency_key,
            "filename": file.filename,
            "size": file_size,
            "content_type": file.content_type,
            "uploaded_at": now.isoformat(),
            "bucket": target_bucket,
            "path": object_name,
            "partition_path": partition_path
        }
        
        # Upload metadata file
        metadata_object_name = f"{partition_path}/{base_name}_{idempotency_key}_file_metadata.json"
        minio_client.upload_json(
            target_bucket,
            metadata_object_name,
            metadata
        )
        
        return {
            "status": "success",
            "metadata": metadata
        }
    except Exception as e:
        logger.error(f"File upload failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch")
async def upload_batch(files: list[UploadFile] = File(...)):
    """
    Upload multiple files
    
    Args:
        files: List of files to upload
        
    Returns:
        Batch upload result
    """
    try:
        logger.info(f"Batch uploading {len(files)} files")
        # TODO: Implement batch file upload
        return {
            "status": "success",
            "files_count": len(files),
            "files": [f.filename for f in files]
        }
    except Exception as e:
        logger.error(f"Batch upload failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
