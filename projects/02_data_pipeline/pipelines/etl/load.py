"""
ETL Pipeline - Load

TODO: Implement data loading to destination

Learning objectives:
1. Load data to data warehouse
2. Handle upserts/updates
3. Manage data partitioning
4. Implement idempotent loads

Reference: DE Zoomcamp Module 2 & 3
"""

import pandas as pd
from typing import Optional


def load_to_database(
    df: pd.DataFrame,
    connection_string: str,
    table_name: str,
    if_exists: str = "append"
) -> int:
    """
    TODO: Load data to database
    
    Consider:
    - Batch size for large datasets
    - Upsert logic
    - Index management
    
    Args:
        df: DataFrame to load
        connection_string: Database connection
        table_name: Target table
        if_exists: Behavior if table exists (append, replace, fail)
        
    Returns:
        Number of rows loaded
    """
    raise NotImplementedError("Implement database loading")


def load_to_bigquery(
    df: pd.DataFrame,
    project_id: str,
    dataset: str,
    table: str,
    if_exists: str = "append"
) -> int:
    """
    TODO: Load data to BigQuery
    
    Consider:
    - Schema definition
    - Partitioning
    - Clustering
    - Write disposition
    
    Args:
        df: DataFrame to load
        project_id: GCP project ID
        dataset: BigQuery dataset
        table: Table name
        if_exists: Write disposition
        
    Returns:
        Number of rows loaded
    """
    raise NotImplementedError("Implement BigQuery loading")


def load_to_file(
    df: pd.DataFrame,
    file_path: str,
    file_type: str = "parquet",
    partition_cols: list = None
) -> str:
    """
    TODO: Load data to file
    
    Consider:
    - File format (parquet, csv, json)
    - Compression
    - Partitioning
    
    Args:
        df: DataFrame to load
        file_path: Output path
        file_type: Output format
        partition_cols: Columns to partition by
        
    Returns:
        Path to written file(s)
    """
    raise NotImplementedError("Implement file loading")


def main():
    """TODO: Run loading pipeline"""
    print("TODO: Implement loading pipeline")


if __name__ == "__main__":
    main()
