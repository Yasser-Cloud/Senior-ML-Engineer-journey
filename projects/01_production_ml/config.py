"""
Configuration for the ML Pipeline

TODO: Customize these settings for your project
- Adjust model architecture parameters
- Set your data paths
- Configure MLflow tracking
"""

from dataclasses import dataclass
from typing import Optional
import os


@dataclass
class Config:
    """
    Configuration class for the ML pipeline.
    
    TODO: Modify these values based on your project needs.
    """
    
    # ===== Data Configuration =====
    # TODO: Set your data paths
    data_path: str = "data/"
    train_file: str = "train.csv"
    test_file: str = "test.csv"
    
    # ===== Model Configuration =====
    # TODO: Adjust based on your model architecture
    model_name: str = "your_model_name"
    input_size: int = 10  # TODO: Set based on your feature count
    hidden_size: int = 64  # TODO: Experiment with different sizes
    output_size: int = 2  # TODO: Set based on number of classes
    dropout: float = 0.2
    
    # ===== Training Configuration =====
    # TODO: Tune these hyperparameters
    batch_size: int = 32
    num_epochs: int = 10
    learning_rate: float = 1e-3
    weight_decay: float = 1e-5
    
    # ===== MLflow Configuration =====
    # TODO: Set your experiment name and tracking URI
    experiment_name: str = "production_ml"
    tracking_uri: str = "file:./mlruns"  # Local tracking
    # tracking_uri: str = "http://localhost:5000"  # Remote server
    
    # ===== Paths =====
    model_dir: str = "models/"
    log_dir: str = "logs/"
    
    def __post_init__(self):
        """Create directories if they don't exist."""
        os.makedirs(self.model_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)


# Global config instance
config = Config()
