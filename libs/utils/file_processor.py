"""File Processing Service"""
import logging
import pandas as pd
from typing import Optional, Dict, Any
from pathlib import Path

logger = logging.getLogger(__name__)


class FileProcessor:
    """Processor for different file formats"""
    
    SUPPORTED_FORMATS = {
        '.csv': 'csv',
        '.json': 'json',
        '.parquet': 'parquet',
        '.xlsx': 'excel',
        '.xls': 'excel'
    }
    
    @staticmethod
    def detect_format(file_path: str) -> Optional[str]:
        """
        Detect file format from extension
        
        Args:
            file_path: Path to file
            
        Returns:
            File format type
        """
        suffix = Path(file_path).suffix.lower()
        return FileProcessor.SUPPORTED_FORMATS.get(suffix)
    
    @staticmethod
    def process_csv(file_path: str, **kwargs) -> pd.DataFrame:
        """
        Process CSV file
        
        Args:
            file_path: Path to CSV file
            **kwargs: pandas read_csv parameters
            
        Returns:
            DataFrame with parsed data
        """
        try:
            logger.info(f"Processing CSV: {file_path}")
            df = pd.read_csv(file_path, **kwargs)
            logger.info(f"CSV processed: {len(df)} rows, {len(df.columns)} columns")
            return df
        except Exception as e:
            logger.error(f"CSV processing failed: {str(e)}")
            raise
    
    @staticmethod
    def process_json(file_path: str, **kwargs) -> pd.DataFrame:
        """
        Process JSON file
        
        Args:
            file_path: Path to JSON file
            **kwargs: pandas read_json parameters
            
        Returns:
            DataFrame with parsed data
        """
        try:
            logger.info(f"Processing JSON: {file_path}")
            df = pd.read_json(file_path, **kwargs)
            logger.info(f"JSON processed: {len(df)} rows")
            return df
        except Exception as e:
            logger.error(f"JSON processing failed: {str(e)}")
            raise
    
    @staticmethod
    def process_parquet(file_path: str) -> pd.DataFrame:
        """
        Process Parquet file
        
        Args:
            file_path: Path to Parquet file
            
        Returns:
            DataFrame with parsed data
        """
        try:
            logger.info(f"Processing Parquet: {file_path}")
            df = pd.read_parquet(file_path)
            logger.info(f"Parquet processed: {len(df)} rows")
            return df
        except Exception as e:
            logger.error(f"Parquet processing failed: {str(e)}")
            raise
    
    @staticmethod
    def process_excel(file_path: str, sheet_name: str = 0, **kwargs) -> pd.DataFrame:
        """
        Process Excel file
        
        Args:
            file_path: Path to Excel file
            sheet_name: Sheet to read
            **kwargs: pandas read_excel parameters
            
        Returns:
            DataFrame with parsed data
        """
        try:
            logger.info(f"Processing Excel: {file_path} (sheet: {sheet_name})")
            df = pd.read_excel(file_path, sheet_name=sheet_name, **kwargs)
            logger.info(f"Excel processed: {len(df)} rows")
            return df
        except Exception as e:
            logger.error(f"Excel processing failed: {str(e)}")
            raise
    
    @staticmethod
    def process_file(file_path: str, **kwargs) -> Optional[pd.DataFrame]:
        """
        Process file based on its format
        
        Args:
            file_path: Path to file
            **kwargs: Format-specific parameters
            
        Returns:
            Processed DataFrame or None if format not supported
        """
        file_format = FileProcessor.detect_format(file_path)
        
        if not file_format:
            logger.error(f"Unsupported file format: {file_path}")
            return None
        
        if file_format == 'csv':
            return FileProcessor.process_csv(file_path, **kwargs)
        elif file_format == 'json':
            return FileProcessor.process_json(file_path, **kwargs)
        elif file_format == 'parquet':
            return FileProcessor.process_parquet(file_path)
        elif file_format == 'excel':
            return FileProcessor.process_excel(file_path, **kwargs)
