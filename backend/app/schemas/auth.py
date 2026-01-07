"""
Authentication request/response schemas.
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TokenData(BaseModel):
    """Data extracted from JWT token."""
    user_id: str
    email: Optional[str] = None
    exp: Optional[datetime] = None


class TokenResponse(BaseModel):
    """JWT token response."""
    access_token: str
    token_type: str = "bearer"
    expires_in: int  # Seconds until expiration


class LoginRequest(BaseModel):
    """Login request payload."""
    email: str
    password: str


class SignupRequest(BaseModel):
    """Signup request payload."""
    email: str
    password: str
    name: Optional[str] = None
