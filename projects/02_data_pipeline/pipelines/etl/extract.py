"""
ETL Pipeline - Extract

TODO: Implement data extraction from source

Learning objectives:
1. Connect to data source
2. Extract data with appropriate filters
3. Handle pagination for large datasets
4. Implement retry logic

Reference: DE Zoomcamp Module 2
"""

import os
from typing import Optional
import pandas as pd


def extract_from_api(url: str, params: dict = None) -> dict:
    """
    TODO: Extract data from REST API
    
    Consider:
    - Authentication
    - Rate limiting
    - Pagination
    - Error handling
    
    Args:
        url: API endpoint URL
        params: Query parameters
        
    Returns:
        API response data
    """
    raise NotImplementedError("Implement API extraction")


def extract_from_database(
    connection_string: str,
    query: str
) -> pd.DataFrame:
    """
    TODO: Extract data from database
    
    Consider:
    - Connection pooling
    - Query optimization
    - Large result sets (chunking)
    
    Args:
        connection_string: Database connection string
        query: SQL query
        
    Returns:
        DataFrame with results
    """
    raise NotImplementedError("Implement database extraction")


def extract_from_file(file_path: str, file_type: str = "csv") -> pd.DataFrame:
    """
    TODO: Extract data from file
    
    Supported types:
    - CSV
    - JSON
    - Parquet
    - Excel
    
    Args:
        file_path: Path to file
        file_type: Type of file
        
    Returns:
        DataFrame with data
    """
    raise NotImplementedError("Implement file extraction")


def main():
    """TODO: Run extraction process"""
    print("TODO: Implement extraction pipeline")


if __name__ == "__main__":
    main()
