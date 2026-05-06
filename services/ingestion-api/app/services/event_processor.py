"""Event Processing Service"""
import logging
from typing import Dict, Any, Optional
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class EventProcessor:
    """Process and handle incoming events"""
    
    def __init__(self):
        """Initialize event processor"""
        self.processed_events = []
        self.failed_events = []
        self.processed_keys = set()
        logger.info("Event processor initialized")
    
    def process_event(self, event_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process an incoming event
        
        Args:
            event_data: Event payload
            
        Returns:
            Processing result
        """
        try:
            logger.info(f"Processing event: {event_data.get('event_name')}")
            
            # Check idempotency
            idempotency_key = event_data.get('idempotency_key')
            if idempotency_key and idempotency_key in self.processed_keys:
                logger.info(f"Idempotency key {idempotency_key} already processed. Skipping.")
                return {
                    "status": "success",
                    "event_id": "cached",
                    "message": "Event already processed (idempotency hit)"
                }
            
            # Validate event
            if not self._validate_event(event_data):
                raise ValueError("Invalid event structure or unsupported schema version")
            
            # Enrich event with metadata
            enriched_event = self._enrich_event(event_data)
            
            # Store event
            self.processed_events.append(enriched_event)
            if idempotency_key:
                self.processed_keys.add(idempotency_key)
            
            logger.info(f"Event processed successfully: {enriched_event.get('event_id')}")
            return {
                "status": "success",
                "event_id": enriched_event.get('event_id'),
                "message": "Event processed"
            }
        except Exception as e:
            logger.error(f"Event processing failed: {str(e)}")
            self.failed_events.append(event_data)
            raise
    
    def _validate_event(self, event_data: Dict[str, Any]) -> bool:
        """
        Validate event structure
        
        Args:
            event_data: Event payload
            
        Returns:
            Validation result
        """
        required_fields = ['event_type', 'event_name', 'data', 'schema_version']
        if not all(field in event_data for field in required_fields):
            return False
            
        if event_data.get('schema_version') != "1.0":
            logger.warning(f"Unsupported schema version: {event_data.get('schema_version')}")
            return False
            
        return True
    
    def _enrich_event(self, event_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enrich event with additional metadata
        
        Args:
            event_data: Event payload
            
        Returns:
            Enriched event
        """
        event_id = f"evt_{hash(event_data.get('event_name'))}_" + \
                   str(int(datetime.now().timestamp() * 1000))[-8:]
        
        enriched = {
            **event_data,
            'event_id': event_id,
            'processed_at': datetime.now().isoformat(),
            'source': event_data.get('source', 'unknown')
        }
        return enriched
    
    def get_processed_events(self) -> list:
        """Get list of processed events"""
        return self.processed_events
    
    def get_failed_events(self) -> list:
        """Get list of failed events"""
        return self.failed_events
    
    def get_event_stats(self) -> Dict[str, Any]:
        """Get event processing statistics"""
        return {
            "processed_count": len(self.processed_events),
            "failed_count": len(self.failed_events),
            "total_count": len(self.processed_events) + len(self.failed_events),
            "success_rate": (
                len(self.processed_events) / 
                (len(self.processed_events) + len(self.failed_events))
                if (len(self.processed_events) + len(self.failed_events)) > 0 else 0
            )
        }
