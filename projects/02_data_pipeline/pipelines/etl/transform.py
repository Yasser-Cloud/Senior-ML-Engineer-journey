"""
ETL Pipeline - Transform

TODO: Implement data transformations

Learning objectives:
1. Clean data (handle missing values, outliers)
2. Transform data types
3. Create derived features
4. Apply business logic
5. Validate data quality

Reference: DE Zoomcamp Module 2
"""

import pandas as pd
import numpy as np
from typing import List, Optional


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    TODO: Clean the data
    
    Consider:
    - Handle missing values (drop, impute)
    - Remove duplicates
    - Handle outliers
    - Fix data types
    
    Args:
        df: Input DataFrame
        
    Returns:
        Cleaned DataFrame
    """
    raise NotImplementedError("Implement data cleaning")


def transform_data(df: pd.DataFrame, config: dict = None) -> pd.DataFrame:
    """
    TODO: Transform the data
    
    Consider:
    - Feature engineering
    - Encoding categorical variables
    - Normalization/scaling
    - Creating derived columns
    
    Args:
        df: Input DataFrame
        config: Transformation configuration
        
    Returns:
        Transformed DataFrame
    """
    raise NotImplementedError("Implement transformations")


def validate_data(df: pd.DataFrame, rules: dict) -> tuple:
    """
    TODO: Validate data quality
    
    Checks:
    - Required columns exist
    - Data types correct
    - Value ranges valid
    - No nulls in required fields
    
    Args:
        df: DataFrame to validate
        rules: Validation rules
        
    Returns:
        Tuple of (is_valid, error_messages)
    """
    raise NotImplementedError("Implement validation")


def main():
    """TODO: Run transformation pipeline"""
    print("TODO: Implement transformation pipeline")


if __name__ == "__main__":
    main()
