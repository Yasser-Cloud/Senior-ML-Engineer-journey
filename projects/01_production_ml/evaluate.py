"""
Model Evaluation Script

TODO: Implement the following as part of Phase 1 learning:
1. Load a trained model from disk
2. Run predictions on test data
3. Compute evaluation metrics (accuracy, precision, recall, F1)
4. Log results to MLflow
5. Save evaluation results to file

Reference: Made With ML Evaluation lesson
"""

import argparse
import torch
from torch.utils.data import DataLoader, TensorDataset
import json
from typing import Dict, Any


def load_model(model_path: str, input_size: int, hidden_size: int, output_size: int):
    """
    Load a trained model from disk.
    
    Args:
        model_path: Path to saved model weights
        input_size: Model input dimension
        hidden_size: Hidden layer size
        output_size: Number of output classes
    
    TODO: Implement model loading
    Hint: Use torch.load() and model.load_state_dict()
    
    Returns:
        Loaded model in eval mode
    """
    raise NotImplementedError("Implement model loading")


def evaluate_model(model, dataloader, device: str) -> tuple:
    """
    Run evaluation on test data.
    
    Args:
        model: PyTorch model
        dataloader: Test data loader
        device: 'cuda' or 'cpu'
    
    TODO: Implement evaluation loop
    1. Set model to eval mode
    2. Iterate through dataloader
    3. Collect predictions and labels
    
    Returns:
        Tuple of (predictions, labels, probabilities)
    """
    raise NotImplementedError("Implement evaluation")


def compute_metrics(y_true, y_pred) -> Dict[str, float]:
    """
    Compute evaluation metrics.
    
    TODO: Implement metric computation
    Required metrics:
    - accuracy
    - precision (weighted average)
    - recall (weighted average)
    - f1 score (weighted average)
    
    Hint: Use sklearn.metrics or implement from scratch
    
    Returns:
        Dictionary with metric names and values
    """
    raise NotImplementedError("Implement metrics")


def log_to_mlflow(metrics: Dict[str, float], experiment_name: str):
    """
    Log evaluation results to MLflow.
    
    TODO: Implement MLflow logging
    1. Set tracking URI and experiment
    2. Start a run
    3. Log all metrics
    
    Reference: See mlflow_tracking.ipynb notebook
    """
    raise NotImplementedError("Implement MLflow logging")


def main(args):
    """
    Main evaluation pipeline.
    
    TODO: Orchestrate the evaluation:
    1. Load test data (create synthetic or load from file)
    2. Load trained model
    3. Run evaluation
    4. Compute and print metrics
    5. Optionally log to MLflow
    """
    print("TODO: Implement evaluation pipeline")
    print(f"Model path: {args.model_path}")
    print(f"Input size: {args.input_size}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_path", type=str, default="models/best_model.pt")
    parser.add_argument("--input_size", type=int, default=10)
    parser.add_argument("--hidden_size", type=int, default=64)
    parser.add_argument("--output_size", type=int, default=2)
    parser.add_argument("--batch_size", type=int, default=32)
    parser.add_argument("--log_mlflow", action="store_true")
    
    args = parser.parse_args()
    main(args)
