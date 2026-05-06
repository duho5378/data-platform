"""MinIO Client for File Storage"""
import logging
from typing import Optional, BinaryIO
from minio import Minio
from minio.error import S3Error

logger = logging.getLogger(__name__)


class MinIOClient:
    """MinIO client wrapper for file operations"""
    
    def __init__(self, endpoint: str, access_key: str, secret_key: str):
        """
        Initialize MinIO client
        
        Args:
            endpoint: MinIO server endpoint
            access_key: Access key
            secret_key: Secret key
        """
        self.client = Minio(
            endpoint,
            access_key=access_key,
            secret_key=secret_key,
            secure=False
        )
        logger.info(f"MinIO client initialized for {endpoint}")
    
    def upload_file(
        self,
        bucket: str,
        object_name: str,
        file_path: str,
        content_type: str = "application/octet-stream"
    ) -> bool:
        """
        Upload a file to MinIO
        
        Args:
            bucket: Bucket name
            object_name: Object name in bucket
            file_path: Local file path
            content_type: MIME type
            
        Returns:
            Success status
        """
        try:
            self.client.fput_object(
                bucket,
                object_name,
                file_path,
                content_type=content_type
            )
            logger.info(f"File uploaded: {bucket}/{object_name}")
            return True
        except S3Error as e:
            logger.error(f"Upload failed: {str(e)}")
            return False
            
    def upload_json(
        self,
        bucket: str,
        object_name: str,
        data: dict
    ) -> bool:
        """
        Upload a JSON object directly from memory
        """
        try:
            import json
            import io
            
            json_str = json.dumps(data)
            json_bytes = json_str.encode('utf-8')
            bytes_io = io.BytesIO(json_bytes)
            
            self.client.put_object(
                bucket,
                object_name,
                data=bytes_io,
                length=len(json_bytes),
                content_type="application/json"
            )
            logger.info(f"JSON uploaded: {bucket}/{object_name}")
            return True
        except Exception as e:
            logger.error(f"JSON upload failed: {str(e)}")
            return False
    
    def download_file(
        self,
        bucket: str,
        object_name: str,
        file_path: str
    ) -> bool:
        """
        Download a file from MinIO
        
        Args:
            bucket: Bucket name
            object_name: Object name
            file_path: Local file path to save
            
        Returns:
            Success status
        """
        try:
            self.client.fget_object(bucket, object_name, file_path)
            logger.info(f"File downloaded: {bucket}/{object_name}")
            return True
        except S3Error as e:
            logger.error(f"Download failed: {str(e)}")
            return False
    
    def list_objects(self, bucket: str, prefix: str = "") -> list:
        """
        List objects in bucket
        
        Args:
            bucket: Bucket name
            prefix: Object prefix
            
        Returns:
            List of object names
        """
        try:
            objects = self.client.list_objects(bucket, prefix=prefix)
            return [obj.object_name for obj in objects]
        except S3Error as e:
            logger.error(f"List failed: {str(e)}")
            return []
    
    def delete_object(self, bucket: str, object_name: str) -> bool:
        """
        Delete an object from MinIO
        
        Args:
            bucket: Bucket name
            object_name: Object name
            
        Returns:
            Success status
        """
        try:
            self.client.remove_object(bucket, object_name)
            logger.info(f"Object deleted: {bucket}/{object_name}")
            return True
        except S3Error as e:
            logger.error(f"Delete failed: {str(e)}")
            return False
