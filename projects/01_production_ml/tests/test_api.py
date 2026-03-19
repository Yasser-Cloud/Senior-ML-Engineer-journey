"""
API Tests

TODO: Write tests for your FastAPI prediction service

Testing checklist:
[ ] Test health endpoint returns 200
[ ] Test prediction with valid input
[ ] Test prediction with invalid input (wrong feature count)
[ ] Test prediction with empty input
[ ] Test error handling when model not loaded

Reference: Made With ML Testing lesson
"""

import pytest
from fastapi.testclient import TestClient


class TestHealthEndpoint:
    """Tests for the /health endpoint"""
    
    def test_health_returns_200(self):
        """
        TODO: Implement health check test
        - Create test client
        - Call GET /health
        - Assert status code is 200
        - Assert response contains status field
        """
        raise NotImplementedError("Implement health endpoint test")


class TestPredictEndpoint:
    """Tests for the /predict endpoint"""
    
    def test_predict_valid_input(self):
        """
        TODO: Test prediction with valid input
        - Create valid feature array
        - Call POST /predict
        - Assert status code is 200
        - Assert response contains predictions
        """
        raise NotImplementedError("Implement valid input test")
    
    def test_predict_wrong_feature_count(self):
        """
        TODO: Test prediction with wrong number of features
        - Send request with wrong feature dimensions
        - Assert status code is 400 (Bad Request)
        """
        raise NotImplementedError("Implement wrong features test")
    
    def test_predict_empty_input(self):
        """
        TODO: Test prediction with empty input
        - Send request with empty features list
        - Determine expected behavior
        """
        raise NotImplementedError("Implement empty input test")


class TestErrorHandling:
    """Tests for error handling"""
    
    def test_model_not_loaded(self):
        """
        TODO: Test behavior when model is not loaded
        - Mock scenario where model fails to load
        - Test that API returns appropriate error
        """
        raise NotImplementedError("Implement model not loaded test")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
