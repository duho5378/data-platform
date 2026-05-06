"""Database Extraction Service"""
import logging
from typing import Optional, List, Dict, Any
import sqlalchemy as sa
from sqlalchemy import create_engine, inspect, text

logger = logging.getLogger(__name__)


class DBExtractor:
    """Extract data from databases"""
    
    def __init__(self, connection_string: str):
        """
        Initialize DB extractor
        
        Args:
            connection_string: SQLAlchemy connection string
        """
        self.connection_string = connection_string
        try:
            self.engine = create_engine(connection_string)
            logger.info("DB extractor initialized")
        except Exception as e:
            logger.error(f"Failed to initialize DB extractor: {str(e)}")
            raise
    
    def get_tables(self) -> List[str]:
        """
        Get list of tables in database
        
        Returns:
            List of table names
        """
        try:
            inspector = inspect(self.engine)
            tables = inspector.get_table_names()
            logger.info(f"Found {len(tables)} tables")
            return tables
        except Exception as e:
            logger.error(f"Failed to get tables: {str(e)}")
            return []
    
    def get_table_info(self, table_name: str) -> Dict[str, Any]:
        """
        Get information about a table
        
        Args:
            table_name: Name of table
            
        Returns:
            Table information
        """
        try:
            inspector = inspect(self.engine)
            columns = inspector.get_columns(table_name)
            row_count = self.get_row_count(table_name)
            
            return {
                "table_name": table_name,
                "row_count": row_count,
                "columns": [
                    {
                        "name": col['name'],
                        "type": str(col['type']),
                        "nullable": col['nullable']
                    }
                    for col in columns
                ]
            }
        except Exception as e:
            logger.error(f"Failed to get table info: {str(e)}")
            return {}
    
    def get_row_count(self, table_name: str) -> int:
        """
        Get row count for a table
        
        Args:
            table_name: Name of table
            
        Returns:
            Row count
        """
        try:
            with self.engine.connect() as conn:
                result = conn.execute(
                    text(f"SELECT COUNT(*) as count FROM {table_name}")
                )
                return result.fetchone()[0]
        except Exception as e:
            logger.error(f"Failed to get row count: {str(e)}")
            return 0
    
    def extract_table(
        self,
        table_name: str,
        columns: Optional[List[str]] = None,
        where_clause: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Extract data from a table
        
        Args:
            table_name: Name of table
            columns: Specific columns to extract (None = all)
            where_clause: WHERE clause for filtering
            limit: Limit number of rows
            
        Returns:
            List of rows
        """
        try:
            logger.info(f"Extracting from table: {table_name}")
            
            # Build query
            col_list = ", ".join(columns) if columns else "*"
            query = f"SELECT {col_list} FROM {table_name}"
            
            if where_clause:
                query += f" WHERE {where_clause}"
            
            if limit:
                query += f" LIMIT {limit}"
            
            with self.engine.connect() as conn:
                result = conn.execute(text(query))
                rows = [dict(row._mapping) for row in result.fetchall()]
                logger.info(f"Extracted {len(rows)} rows")
                return rows
        except Exception as e:
            logger.error(f"Extraction failed: {str(e)}")
            raise
    
    def extract_table_incremental(
        self,
        table_name: str,
        modified_column: str,
        last_modified: str,
        batch_size: int = 10000
    ) -> List[Dict[str, Any]]:
        """
        Extract data incrementally based on modified timestamp
        
        Args:
            table_name: Name of table
            modified_column: Column containing modification timestamp
            last_modified: Last known modification timestamp
            batch_size: Number of rows per batch
            
        Returns:
            List of new/modified rows
        """
        try:
            logger.info(f"Incremental extraction from {table_name}")
            
            where_clause = f"{modified_column} > '{last_modified}'"
            query = f"""
                SELECT * FROM {table_name}
                WHERE {where_clause}
                ORDER BY {modified_column}
                LIMIT {batch_size}
            """
            
            with self.engine.connect() as conn:
                result = conn.execute(text(query))
                rows = [dict(row._mapping) for row in result.fetchall()]
                logger.info(f"Incremental extraction: {len(rows)} rows")
                return rows
        except Exception as e:
            logger.error(f"Incremental extraction failed: {str(e)}")
            raise
    
    def close(self):
        """Close database connection"""
        try:
            self.engine.dispose()
            logger.info("DB extractor closed")
        except Exception as e:
            logger.error(f"Failed to close DB extractor: {str(e)}")
