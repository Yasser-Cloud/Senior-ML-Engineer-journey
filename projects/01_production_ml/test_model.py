"""
Model Tests

TODO: Write unit tests for your model

Testing checklist:
[ ] Test model creation with valid parameters
[ ] Test model forward pass output shape
[ ] Test model handles different batch sizes
[ ] Test model parameter count is reasonable
[ ] Test invalid model configurations raise errors

Reference: Made With ML Testing lesson
"""

import pytest
import torch
import numpy as np


class TestModelCreation:
    """Tests for model creation"""
    
    def test_model_creates_successfully(self):
        """
        TODO: Test that model can be created with valid parameters
        """
        raise NotImplementedError("Implement test")
    
    def test_model_forward_pass_shape(self):
        """
        TODO: Test that forward pass produces correct output shape
        
        Steps:
        1. Create model with known input_size and output_size
        2. Create sample input tensor
        3. Run forward pass
        4. Assert output shape matches expected
        """
        raise NotImplementedError("Implement test")
    
    def test_model_different_batch_sizes(self):
        """
        TODO: Test model handles different batch sizes
        
        Try batch sizes: 1, 16, 32, 64
        """
        raise NotImplementedError("Implement test")


class TestModelParameters:
    """Tests for model parameters"""
    
    def test_parameter_count(self):
        """
        TODO: Test that model has expected number of parameters
        
        Steps:
        1. Create model
        2. Count parameters
        3. Assert count is reasonable (not zero, not too large)
        """
        raise NotImplementedError("Implement test")
    
    def test_parameters_are_trainable(self):
        """
        TODO: Test that all parameters require gradients
        """
        raise NotImplementedError("Implement test")


class TestDataProcessing:
    """Tests for data processing"""
    
    def test_data_shape(self):
        """
        TODO: Test data has correct shape after processing
        """
        raise NotImplementedError("Implement test")
    
    def test_data_no_nan_values(self):
        """
        TODO: Test processed data contains no NaN values
        """
        raise NotImplementedError("Implement test")
    
    def test_data_no_inf_values(self):
        """
        TODO: Test processed data contains no Inf values
        """
        raise NotImplementedError("Implement test")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
