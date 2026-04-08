"""
User Routes - Registration and Login

TODO: Implement user registration and login endpoints

Learning objectives:
1. Create registration endpoint
2. Create login endpoint
3. Return JWT tokens
4. Handle validation errors

Reference: FastAPI Security Tutorial
"""

from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr
from typing import Optional

from users.models import User
from auth.jwt_handler import create_access_token
from auth.password import hash_password, verify_password


router = APIRouter(prefix="/auth", tags=["authentication"])


# Request/Response models
class UserRegister(BaseModel):
    """Registration request"""
    email: EmailStr
    username: str
    password: str


class UserLogin(BaseModel):
    """Login request"""
    username: str
    password: str


class UserResponse(BaseModel):
    """User response (no password)"""
    id: int
    email: str
    username: str
    is_active: bool


class TokenResponse(BaseModel):
    """Token response"""
    access_token: str
    token_type: str = "bearer"


@router.post("/register", response_model=UserResponse)
async def register(user_data: UserRegister):
    """
    TODO: Register a new user
    
    Steps:
    1. Validate input (email format, password strength)
    2. Check if user exists
    3. Hash password
    4. Create user in database
    5. Return user data (no password)
    
    Args:
        user_data: Registration data
        
    Returns:
        Created user
        
    Raises:
        HTTPException: If user exists or validation fails
    """
    raise NotImplementedError("Implement registration")


@router.post("/login", response_model=TokenResponse)
async def login(user_data: UserLogin):
    """
    TODO: Login user and return JWT token
    
    Steps:
    1. Find user by username
    2. Verify password
    3. Create JWT token
    4. Return token
    
    Args:
        user_data: Login credentials
        
    Returns:
        JWT token
        
    Raises:
        HTTPException: If credentials invalid
    """
    raise NotImplementedError("Implement login")


@router.get("/me", response_model=UserResponse)
async def get_current_user(current_user: User = Depends()):
    """
    TODO: Get current authenticated user
    
    This endpoint requires authentication.
    Use the JWT token in Authorization header.
    
    Returns:
        Current user data
    """
    raise NotImplementedError("Implement get current user")


@router.put("/me", response_model=UserResponse)
async def update_current_user(
    update_data: dict,
    current_user: User = Depends()
):
    """
    TODO: Update current user
    
    Args:
        update_data: Fields to update
        
    Returns:
        Updated user data
    """
    raise NotImplementedError("Implement update user")


@router.delete("/me")
async def delete_current_user(current_user: User = Depends()):
    """
    TODO: Delete current user (soft delete)
    
    Set is_active = False instead of actual deletion.
    """
    raise NotImplementedError("Implement delete user")


if __name__ == "__main__":
    print("User routes defined")
