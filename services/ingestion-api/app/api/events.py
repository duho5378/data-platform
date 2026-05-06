"""Event API Endpoints"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import logging
import uuid
from ..services.event_processor import EventProcessor

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/events", tags=["events"])
processor = EventProcessor()


class EventPayload(BaseModel):
    """Event payload schema"""
    schema_version: str = "1.0"
    idempotency_key: Optional[str] = None
    event_type: str
    event_name: str
    data: Dict[str, Any]
    timestamp: Optional[str] = None
    source: Optional[str] = None


@router.post("/send")
async def send_event(event: EventPayload):
    """
    Send/POST an event for processing
    
    Args:
        event: Event payload
        
    Returns:
        Event processing result
    """
    try:
        logger.info(f"Processing event: {event.event_name} (type: {event.event_type})")
        
        # Ensure idempotency_key
        if not event.idempotency_key:
            event.idempotency_key = str(uuid.uuid4())
            
        event_dict = event.model_dump()
        result = processor.process_event(event_dict)
        
        return result
    except Exception as e:
        logger.error(f"Event processing failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status/{event_id}")
async def get_event_status(event_id: str):
    """
    Get event processing status
    
    Args:
        event_id: Event identifier
        
    Returns:
        Event status information
    """
    try:
        logger.info(f"Checking status for event: {event_id}")
        # TODO: Implement status checking
        return {
            "event_id": event_id,
            "status": "processing",
            "progress": "50%"
        }
    except Exception as e:
        logger.error(f"Status check failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
