"""Configuration for Ingestion API"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""
    
    # API Configuration
    api_title: str = "Data Ingestion API"
    api_version: str = "1.0.0"
    
    # CORS Configuration
    cors_origins: List[str] = ["*"]
    
    # Database Configuration
    database_url: str = "postgresql://user:password@localhost:5432/data_platform"
    
    # ClickHouse Configuration
    clickhouse_host: str = "localhost"
    clickhouse_port: int = 9000
    clickhouse_db: str = "default"
    
    # MinIO Configuration
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_bucket: str = "data-platform"
    
    # File Upload Configuration
    max_upload_size: int = 5 * 1024 * 1024 * 1024  # 5GB
    allowed_file_types: List[str] = ["csv", "json", "parquet", "xlsx", "xls"]
    
    # Database Extraction Configuration
    db_extraction_batch_size: int = 10000
    db_extraction_timeout: int = 3600  # 1 hour
    
    # Event Processing Configuration
    event_queue_size: int = 10000
    event_processing_timeout: int = 300  # 5 minutes
    
    # Logging
    log_level: str = "INFO"
    log_format: str = "json"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
