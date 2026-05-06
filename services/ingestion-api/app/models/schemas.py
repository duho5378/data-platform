"""Data Schemas and Models"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


class FileMetadata(BaseModel):
    """File metadata schema"""
    filename: str
    size: int
    content_type: str
    uploaded_at: datetime
    bucket: str
    path: str
    schema_version: str = "1.0"
    idempotency_key: str
    partition_path: str


class Event(BaseModel):
    """Event schema"""
    event_id: str
    schema_version: str = "1.0"
    idempotency_key: str
    event_type: str
    event_name: str
    data: Dict[str, Any]
    source: Optional[str] = None
    created_at: datetime
    status: str = "pending"


class DBSource(BaseModel):
    """Database source configuration"""
    name: str
    connection_string: str
    db_type: str  # postgres, mysql, oracle, etc.
    tables: Optional[List[str]] = None


class DBPull(BaseModel):
    """Database pull job schema"""
    pull_id: str
    source_name: str
    table_name: str
    status: str  # pending, running, completed, failed
    rows_extracted: int = 0
    rows_loaded: int = 0
    created_at: datetime
    updated_at: datetime
    error_message: Optional[str] = None


class IngestRequest(BaseModel):
    """General ingest request"""
    request_id: str
    schema_version: str = "1.0"
    idempotency_key: Optional[str] = None
    ingest_type: str  # file, event, db_pull
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = {}
