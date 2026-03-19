"""
Fine-tuning Data Preparation

TODO: Prepare data for LLM fine-tuning

Learning objectives:
1. Format data for instruction tuning
2. Create train/validation splits
3. Handle different data formats
4. Ensure data quality

Reference: LLM Twin Course Lesson 6
"""

import json
from typing import List, Dict
from pathlib import Path


def load_raw_data(data_path: str) -> List[dict]:
    """
    TODO: Load raw data from source
    
    Consider various formats:
    - JSON/JSONL
    - CSV
    - Database
    
    Args:
        data_path: Path to raw data
        
    Returns:
        List of raw data items
    """
    raise NotImplementedError("Implement data loading")


def format_for_instruction_tuning(
    raw_data: List[dict],
    instruction_template: str = None
) -> List[dict]:
    """
    TODO: Format data for instruction tuning
    
    Common format:
    {
        "instruction": "...",
        "input": "...",
        "output": "..."
    }
    
    Or for chat models:
    {
        "messages": [
            {"role": "system", "content": "..."},
            {"role": "user", "content": "..."},
            {"role": "assistant", "content": "..."}
        ]
    }
    
    Args:
        raw_data: Raw data items
        instruction_template: Template for instructions
        
    Returns:
        Formatted data items
    """
    raise NotImplementedError("Implement formatting")


def split_data(
    data: List[dict],
    train_ratio: float = 0.9,
    val_ratio: float = 0.1
) -> tuple:
    """
    TODO: Split data into train/validation sets
    
    Consider:
    - Stratified splitting
    - Random seed for reproducibility
    - Ensuring no data leakage
    
    Args:
        data: Formatted data
        train_ratio: Fraction for training
        val_ratio: Fraction for validation
        
    Returns:
        Tuple of (train_data, val_data)
    """
    raise NotImplementedError("Implement data splitting")


def validate_data(data: List[dict]) -> tuple:
    """
    TODO: Validate data quality
    
    Checks:
    - Required fields present
    - No empty fields
    - Reasonable length
    - No duplicates
    
    Args:
        data: Data to validate
        
    Returns:
        Tuple of (is_valid, error_messages)
    """
    raise NotImplementedError("Implement validation")


def save_data(data: List[dict], output_path: str, format: str = "jsonl"):
    """
    TODO: Save processed data
    
    Args:
        data: Data to save
        output_path: Output file path
        format: Output format (jsonl, json)
    """
    raise NotImplementedError("Implement saving")


def main(input_path: str, output_dir: str):
    """
    TODO: Run data preparation pipeline
    
    Steps:
    1. Load raw data
    2. Format for instruction tuning
    3. Validate
    4. Split
    5. Save
    """
    print("TODO: Implement data preparation pipeline")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, required=True)
    parser.add_argument("--output", type=str, required=True)
    args = parser.parse_args()
    main(args.input, args.output)
