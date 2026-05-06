import logging
from clickhouse_driver import Client
import pandas as pd

logger = logging.getLogger(__name__)

class ClickHouseClient:
    """ClickHouse client wrapper"""
    
    def __init__(self, host: str, port: int, database: str = 'default', user: str = 'default', password: str = ''):
        self.client = Client(host=host, port=port, database=database, user=user, password=password)
        logger.info(f"ClickHouse client initialized for {host}:{port}/{database}")
        
    def execute(self, query: str, params: dict = None):
        """Execute a general query"""
        try:
            return self.client.execute(query, params)
        except Exception as e:
            logger.error(f"Query execution failed: {str(e)}")
            raise

    def get_clickhouse_type(self, pd_type) -> str:
        """Map Pandas dtype to ClickHouse type"""
        if pd.api.types.is_integer_dtype(pd_type):
            return "Nullable(Int64)"
        elif pd.api.types.is_float_dtype(pd_type):
            return "Nullable(Float64)"
        elif pd.api.types.is_bool_dtype(pd_type):
            return "Nullable(UInt8)"
        elif pd.api.types.is_datetime64_any_dtype(pd_type):
            return "Nullable(DateTime)"
        else:
            return "Nullable(String)"

    def auto_create_table(self, table_name: str, df: pd.DataFrame):
        """Auto create table based on pandas dataframe schema"""
        columns = []
        for col, dtype in df.dtypes.items():
            # Sanitize column name
            safe_col = str(col).replace(' ', '_').replace('-', '_')
            ch_type = self.get_clickhouse_type(dtype)
            columns.append(f"`{safe_col}` {ch_type}")
            
        columns_def = ",\n    ".join(columns)
        
        query = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            {columns_def}
        ) ENGINE = MergeTree()
        ORDER BY tuple()
        """
        logger.info(f"Creating table {table_name} if not exists")
        self.execute(query)

    def insert_dataframe(self, table_name: str, df: pd.DataFrame):
        """Insert pandas dataframe into table"""
        try:
            if df.empty:
                logger.info("DataFrame is empty, skipping insertion")
                return 0
                
            self.auto_create_table(table_name, df)
            
            # Clean column names in df to match what was created
            df.columns = [str(c).replace(' ', '_').replace('-', '_') for c in df.columns]
            
            # Convert timezone-aware datetimes to naive UTC because clickhouse-driver prefers it
            for col in df.select_dtypes(include=['datetimetz']).columns:
                df[col] = df[col].dt.tz_convert('UTC').dt.tz_localize(None)
                
            # Replace NaNs with None for correct insertion into Nullable columns
            df = df.where(pd.notnull(df), None)
            
            records = df.to_dict('records')
            if not records:
                return 0
                
            self.client.execute(f'INSERT INTO {table_name} VALUES', records)
            logger.info(f"Inserted {len(records)} rows into {table_name}")
            return len(records)
        except Exception as e:
            logger.error(f"DataFrame insertion failed: {str(e)}")
            raise
