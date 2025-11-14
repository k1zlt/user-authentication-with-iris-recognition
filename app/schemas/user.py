from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema."""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = None


class UserCreate(UserBase):
    """Schema for user creation."""
    password: str = Field(..., min_length=8)


class UserResponse(UserBase):
    """Schema for user response."""
    id: str = Field(..., alias="_id")
    is_active: bool = True
    created_at: datetime
    has_iris_template: bool = False
    
    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "_id": "507f1f77bcf86cd799439011",
                "username": "johndoe",
                "email": "john@example.com",
                "full_name": "John Doe",
                "is_active": True,
                "created_at": "2024-01-01T00:00:00",
                "has_iris_template": False
            }
        }


class UserLogin(BaseModel):
    """Schema for user login."""
    username: str


class Token(BaseModel):
    """Schema for JWT token."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token data."""
    username: Optional[str] = None


class IrisEnrollmentRequest(BaseModel):
    """Schema for iris enrollment request."""
    username: str


class IrisAuthenticationRequest(BaseModel):
    """Schema for iris authentication request."""
    pass


class IrisEnrollmentResponse(BaseModel):
    """Schema for iris enrollment response."""
    message: str
    username: str
    success: bool


class IrisAuthenticationResponse(BaseModel):
    """Schema for iris authentication response."""
    message: str
    username: Optional[str] = None
    success: bool
    access_token: Optional[str] = None
    token_type: str = "bearer"
