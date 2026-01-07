"""
FastAPI dependencies for dependency injection.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session
from typing import Annotated
from .database import get_db
from .middleware.jwt_middleware import verify_jwt_token
from .schemas.auth import TokenData


# HTTP Bearer security scheme
security = HTTPBearer()


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]
) -> TokenData:
    """
    Extract and verify current user from JWT token.

    This dependency:
    1. Extracts JWT token from Authorization header
    2. Verifies token signature and expiration
    3. Returns TokenData with user_id

    Usage:
        @router.get("/protected")
        def protected_route(current_user: TokenData = Depends(get_current_user)):
            user_id = current_user.user_id
            # Use user_id for database queries
            ...

    Args:
        credentials: HTTP Bearer credentials from Authorization header

    Returns:
        TokenData with verified user information

    Raises:
        HTTPException 401: If token missing, invalid, or expired
    """
    token = credentials.credentials
    token_data = verify_jwt_token(token)
    return token_data


# Type alias for cleaner route signatures
CurrentUser = Annotated[TokenData, Depends(get_current_user)]
DatabaseSession = Annotated[Session, Depends(get_db)]
