import logging
import os
import tempfile
from typing import Optional
from libs.connectors.minio_client import MinIOClient
from libs.connectors.clickhouse_client import ClickHouseClient
from libs.utils.file_processor import FileProcessor

logger = logging.getLogger(__name__)

def load_minio_to_clickhouse(
    task_id: str,
    bucket: str,
    object_name: str,
    target_table: str,
    minio_client: MinIOClient,
    clickhouse_client: ClickHouseClient
) -> dict:
    """
    Download file from MinIO, process it, and load into ClickHouse.
    """
    logger.info(f"Task {task_id}: Starting load from MinIO ({bucket}/{object_name}) to ClickHouse ({target_table})")
    
    # Download file to a temporary directory
    _, ext = os.path.splitext(object_name)
    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as temp_file:
        temp_path = temp_file.name
        
    try:
        # Download from MinIO
        success = minio_client.download_file(bucket, object_name, temp_path)
        if not success:
            raise Exception(f"Failed to download {object_name} from bucket {bucket}")
            
        # Parse file using FileProcessor
        df = FileProcessor.process_file(temp_path)
        if df is None:
            raise Exception(f"Unsupported or unprocessable file format for {object_name}")
            
        logger.info(f"Task {task_id}: Parsed {len(df)} rows from {object_name}")
        
        # Insert into ClickHouse
        rows_inserted = clickhouse_client.insert_dataframe(target_table, df)
        
        return {
            "task_id": task_id,
            "status": "completed",
            "bucket": bucket,
            "object_name": object_name,
            "target_table": target_table,
            "rows_inserted": rows_inserted
        }
        
    except Exception as e:
        logger.error(f"Task {task_id} failed: {str(e)}")
        return {
            "task_id": task_id,
            "status": "failed",
            "error": str(e)
        }
    finally:
        # Cleanup temporary file
        if os.path.exists(temp_path):
            os.remove(temp_path)
