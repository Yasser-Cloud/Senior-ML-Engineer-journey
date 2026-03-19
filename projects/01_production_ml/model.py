"""
Model Definition

TODO: Implement a neural network for your classification task

Learning objectives:
1. Create a PyTorch nn.Module class
2. Define layers in __init__
3. Implement forward pass
4. Add dropout for regularization

Reference: Made With ML Training lesson
           See notebooks/pytorch_basics.ipynb for examples
"""

import torch
import torch.nn as nn
from typing import Optional


class YourModel(nn.Module):
    """
    TODO: Implement your model architecture
    
    Suggested structure:
    - Input layer: size based on your features
    - Hidden layers: experiment with sizes
    - Output layer: size based on number of classes
    - Activation functions: ReLU, etc.
    - Dropout for regularization
    
    Example architecture (adapt to your needs):
        Linear(input_size -> hidden_size)
        ReLU()
        Dropout(dropout_prob)
        Linear(hidden_size -> hidden_size)
        ReLU()
        Dropout(dropout_prob)
        Linear(hidden_size -> output_size)
    """
    
    def __init__(
        self,
        input_size: int,
        hidden_size: int,
        output_size: int,
        dropout: float = 0.2
    ):
        super().__init__()
        
        # TODO: Define your layers here
        # Hint: Use nn.Sequential or define individual layers
        raise NotImplementedError("Implement your model layers")
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        TODO: Implement forward pass
        
        Args:
            x: Input tensor of shape (batch_size, input_size)
            
        Returns:
            Output tensor of shape (batch_size, output_size)
        """
        # TODO: Pass input through your layers
        raise NotImplementedError("Implement forward pass")


class ModelFactory:
    """
    Factory for creating models.
    
    TODO: Implement factory methods to create different model architectures
    This allows easy experimentation with different model types.
    """
    
    @staticmethod
    def create_model(
        model_type: str = "simple",
        input_size: int = 10,
        hidden_size: int = 64,
        output_size: int = 2,
        **kwargs
    ) -> nn.Module:
        """
        Create a model based on type.
        
        TODO: Implement model creation logic
        - Support multiple model types
        - Pass appropriate parameters
        
        Args:
            model_type: Type of model to create
            input_size: Number of input features
            hidden_size: Size of hidden layers
            output_size: Number of output classes
            
        Returns:
            PyTorch model instance
        """
        raise NotImplementedError("Implement model factory")


if __name__ == "__main__":
    # TODO: Test your model
    # 1. Create model instance
    # 2. Print model architecture
    # 3. Test forward pass with sample input
    print("TODO: Test your model implementation")
