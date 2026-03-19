"""
Training Script

TODO: Implement a complete training pipeline

Learning objectives:
1. Load and prepare data
2. Create PyTorch DataLoader
3. Set up loss function and optimizer
4. Implement training loop with validation
5. Log experiments to MLflow
6. Save best model

Reference: Made With ML Training & Tracking lessons
           See notebooks/mlflow_tracking.ipynb for MLflow examples
"""

import os
import argparse
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import mlflow
import mlflow.pytorch
from tqdm import tqdm

from config import config
from model import ModelFactory


def load_data(data_path: str):
    """
    TODO: Implement data loading
    
    Options:
    1. Load from CSV file
    2. Generate synthetic data for testing
    3. Load from database
    
    Returns:
        X_train, y_train, X_val, y_val
    """
    raise NotImplementedError("Implement data loading")


def create_dataloaders(X_train, y_train, X_val, y_val, batch_size: int):
    """
    TODO: Create PyTorch DataLoaders
    
    Steps:
    1. Convert numpy arrays to tensors
    2. Create TensorDataset
    3. Create DataLoader with batch_size
    
    Returns:
        train_loader, val_loader
    """
    raise NotImplementedError("Implement dataloader creation")


def train_epoch(model, dataloader, criterion, optimizer, device):
    """
    TODO: Implement single training epoch
    
    Steps:
    1. Set model to train mode
    2. Iterate through batches
    3. Forward pass -> compute loss -> backward pass -> optimizer step
    4. Track loss and accuracy
    
    Returns:
        avg_loss, accuracy
    """
    raise NotImplementedError("Implement training epoch")


def validate(model, dataloader, criterion, device):
    """
    TODO: Implement validation
    
    Steps:
    1. Set model to eval mode
    2. Disable gradient computation
    3. Compute loss and accuracy on validation set
    
    Returns:
        avg_loss, accuracy
    """
    raise NotImplementedError("Implement validation")


def main(args):
    """
    TODO: Orchestrate the training pipeline
    
    Steps:
    1. Set device (CPU/GPU)
    2. Load data
    3. Create dataloaders
    4. Initialize model, criterion, optimizer
    5. Set up MLflow experiment
    6. Training loop with logging
    7. Save best model
    """
    print("TODO: Implement training pipeline")
    print(f"Arguments: {args}")
    print(f"Config: {config}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train ML model")
    
    # TODO: Add your arguments
    parser.add_argument("--input_size", type=int, default=10, help="Input feature size")
    parser.add_argument("--hidden_size", type=int, default=64, help="Hidden layer size")
    parser.add_argument("--output_size", type=int, default=2, help="Number of classes")
    parser.add_argument("--batch_size", type=int, default=32, help="Batch size")
    parser.add_argument("--epochs", type=int, default=10, help="Number of epochs")
    parser.add_argument("--lr", type=float, default=1e-3, help="Learning rate")
    parser.add_argument("--data_path", type=str, default="data/", help="Path to data")
    
    args = parser.parse_args()
    main(args)
