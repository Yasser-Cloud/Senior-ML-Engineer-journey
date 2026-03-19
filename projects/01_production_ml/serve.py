"""
FastAPI Prediction Service

TODO: Implement a REST API for model predictions

Learning objectives:
1. Create FastAPI application
2. Define request/response models with Pydantic
3. Load trained model on startup
4. Implement prediction endpoint
5. Add health check endpoint
6. Handle errors gracefully

Reference: Made With ML Serving lesson
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import torch

from model import ModelFactory
from config import config


# TODO: Define request/response models using Pydantic
class PredictionRequest(BaseModel):
    """
    TODO: Define the request structure
    
    Should contain:
    - features: List of feature vectors
    """
    pass


class PredictionResponse(BaseModel):
    """
    TODO: Define the response structure
    
    Should contain:
    - predictions: Predicted class labels
    - probabilities: Prediction probabilities (optional)
    """
    pass


# Initialize FastAPI app
app = FastAPI(
    title="ML Prediction API",
    description="TODO: Add your API description",
    version="1.0.0"
)

# Global model variable
model = None


@app.on_event("startup")
async def load_model():
    """
    TODO: Load model on application startup
    
    Steps:
    1. Create model instance
    2. Load saved weights
    3. Set model to eval mode
    4. Store in global variable
    """
    global model
    print("TODO: Implement model loading")
    # Hint: Use ModelFactory and torch.load()


@app.get("/health")
async def health():
    """
    Health check endpoint.
    
    TODO: Return model status along with health
    """
    return {"status": "healthy", "model_loaded": model is not None}


@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    TODO: Implement prediction endpoint
    
    Steps:
    1. Check if model is loaded
    2. Convert input to tensor
    3. Run inference
    4. Return predictions
    
    Error handling:
    - Return 503 if model not loaded
    - Return 400 if input shape is wrong
    """
    raise NotImplementedError("Implement prediction endpoint")


@app.post("/batch_predict")
async def batch_predict(requests: List[PredictionRequest]):
    """
    TODO (Optional): Implement batch prediction for multiple requests
    """
    raise NotImplementedError("Implement batch prediction")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
