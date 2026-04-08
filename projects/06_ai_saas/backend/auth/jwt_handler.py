"""
JWT Handler - JSON Web Token Management

TODO: Implement JWT token creation and validation

Learning objectives:
1. Create JWT tokens for authentication
2. Validate tokens from requests
3. Handle token expiration
4. Secure token storage

Reference: FastAPI Security Tutorial
           https://fastapi.tiangolo.com/tutorial/security/
"""

from datetime import datetime, timedelta
from typing import Optional
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


# TODO: Move to config
SECRET_KEY = "your-secret-key-here"  # Use environment variable in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    TODO: Create a JWT access token
    
    Steps:
    1. Copy data to avoid mutation
    2. Add expiration time
    3. Encode with SECRET_KEY and ALGORITHM
    4. Return token string
    
    Args:
        data: Data to encode (usually {"sub": username})
        expires_delta: Optional custom expiration time
        
    Returns:
        JWT token string
        
    Example:
        token = create_access_token({"sub": "user123"})
    """
    raise NotImplementedError("Implement JWT token creation")


def decode_access_token(token: str) -> dict:
    """
    TODO: Decode and validate a JWT token
    
    Steps:
    1. Decode token with SECRET_KEY and ALGORITHM
    2. Handle expired tokens
    3. Handle invalid tokens
    4. Return payload
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded payload dictionary
        
    Raises:
        HTTPException: If token is invalid or expired
    """
    raise NotImplementedError("Implement JWT token decoding")


# Security scheme for FastAPI
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    """
    TODO: Dependency to get current user from JWT token
    
    This is used as a dependency in protected routes:
    
    @app.get("/protected")
    async def protected_route(user: dict = Depends(get_current_user)):
        return {"user": user}
    
    Args:
        credentials: HTTP Bearer credentials
        
    Returns:
        User information from token
        
    Raises:
        HTTPException: If token is invalid
    """
    raise NotImplementedError("Implement get_current_user dependency")


if __name__ == "__main__":
    # TODO: Test your JWT implementation
    print("Testing JWT handler...")
    
    # Test token creation
    # token = create_access_token({"sub": "test_user"})
    # print(f"Token: {token}")
    
    # Test token decoding
    # payload = decode_access_token(token)
    # print(f"Payload: {payload}")
