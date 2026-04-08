"""
User Pydantic Schemas

TODO: Define request/response schemas for user endpoints

Learning objectives:
1. Use Pydantic for validation
2. Separate request/response models
3. Add field validation
4. Generate OpenAPI documentation
"""

from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)


class UserCreate(UserBase):
    """Schema for user registration"""
    password: str = Field(..., min_length=8)
    
    # TODO: Add password validation
    @validator('password')
    def validate_password(cls, v):
        """
        TODO: Validate password strength
        
        Checks:
        - Minimum 8 characters
        - Contains uppercase
        - Contains lowercase
        - Contains number
        """
        raise NotImplementedError("Implement password validation")


class UserUpdate(BaseModel):
    """Schema for user update"""
    email: Optional[EmailStr] = None
    username: Optional[str] = Field(None, min_length=3, max_length=50)


class UserResponse(BaseModel):
    """Schema for user response (no sensitive data)"""
    id: int
    email: str
    username: str
    is_active: bool
    is_superuser: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    """Schema for login request"""
    username: str
    password: str


class Token(BaseModel):
    """Schema for token response"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for decoded token"""
    username: Optional[str] = None
    user_id: Optional[int] = None
    exp: Optional[datetime] = None


class PasswordChange(BaseModel):
    """Schema for password change"""
    old_password: str
    new_password: str = Field(..., min_length=8)


class PasswordReset(BaseModel):
    """Schema for password reset request"""
    email: EmailStr


if __name__ == "__main__":
    print("User schemas defined")
