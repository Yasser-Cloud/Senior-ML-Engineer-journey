"""
Spark Batch Job

TODO: Implement batch data processing with PySpark

Learning objectives:
1. Create SparkSession
2. Read data from various sources (Parquet, CSV, JSON)
3. Perform data transformations
4. Write results to output

Reference: DE Zoomcamp Module 6
           See notebooks/spark_pipelines.ipynb for examples
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, sum, desc
import argparse


def create_spark_session(app_name: str = "BatchJob"):
    """
    TODO: Create and configure SparkSession
    
    Consider:
    - Local vs cluster mode
    - Memory settings
    - Configurations for your use case
    
    Returns:
        SparkSession instance
    """
    raise NotImplementedError("Implement SparkSession creation")


def read_data(spark, input_path: str, format: str = "parquet"):
    """
    TODO: Read data from source
    
    Args:
        spark: SparkSession
        input_path: Path to input data
        format: Data format (parquet, csv, json)
        
    Returns:
        DataFrame
    """
    raise NotImplementedError("Implement data reading")


def transform_data(df):
    """
    TODO: Apply transformations to your data
    
    Common operations:
    - Filter rows
    - Select columns
    - Aggregate data
    - Join with other datasets
    - Add derived columns
    
    Args:
        df: Input DataFrame
        
    Returns:
        Transformed DataFrame
    """
    raise NotImplementedError("Implement transformations")


def write_data(df, output_path: str, format: str = "parquet", mode: str = "overwrite"):
    """
    TODO: Write DataFrame to output
    
    Consider:
    - Output format
    - Partitioning
    - Compression
    - Mode (overwrite, append)
    
    Args:
        df: DataFrame to write
        output_path: Output location
        format: Output format
        mode: Write mode
    """
    raise NotImplementedError("Implement data writing")


def main(args):
    """
    TODO: Orchestrate the batch job
    
    Steps:
    1. Create Spark session
    2. Read input data
    3. Apply transformations
    4. Write results
    5. Stop Spark session
    """
    print("TODO: Implement batch job pipeline")
    print(f"Input: {args.input}")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, required=True, help="Input path")
    parser.add_argument("--output", type=str, required=True, help="Output path")
    parser.add_argument("--format", type=str, default="parquet", help="Data format")
    
    args = parser.parse_args()
    main(args)
