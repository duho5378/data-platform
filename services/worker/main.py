"""Background Worker for Data Processing"""
import logging
import os
import sys
from typing import Optional

# Ensure libs can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from libs.connectors.minio_client import MinIOClient
from libs.connectors.clickhouse_client import ClickHouseClient
from tasks.loader import load_minio_to_clickhouse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize clients using environment variables
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")

CLICKHOUSE_HOST = os.getenv("CLICKHOUSE_HOST", "localhost")
CLICKHOUSE_PORT = int(os.getenv("CLICKHOUSE_PORT", "9000"))
CLICKHOUSE_DB = os.getenv("CLICKHOUSE_DB", "default")

minio_client = MinIOClient(
    endpoint=MINIO_ENDPOINT,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY
)

clickhouse_client = ClickHouseClient(
    host=CLICKHOUSE_HOST,
    port=CLICKHOUSE_PORT,
    database=CLICKHOUSE_DB
)


def process_task(task_id: str, data: dict) -> Optional[dict]:
    """
    Process a background task
    
    Args:
        task_id: Unique task identifier
        data: Task data
        
    Returns:
        Processing result
    """
    logger.info(f"Processing task: {task_id}")
    
    task_type = data.get("type")
    
    if task_type == "load_minio_to_clickhouse":
        return load_minio_to_clickhouse(
            task_id=task_id,
            bucket=data.get("bucket"),
            object_name=data.get("object_name"),
            target_table=data.get("target_table"),
            minio_client=minio_client,
            clickhouse_client=clickhouse_client
        )
        
    logger.warning(f"Unknown task type: {task_type}")
    return {"task_id": task_id, "status": "failed", "error": "Unknown task type"}


if __name__ == "__main__":
    logger.info("Worker service started")
