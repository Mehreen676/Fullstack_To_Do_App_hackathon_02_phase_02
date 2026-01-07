"""
JWT token verification middleware.
"""
from jose import JWTError, jwt
from fastapi import HTTPException, status
from datetime import datetime, timezone
from ..config import settings
from ..schemas.auth import TokenData
from ..utils.errors import ErrorCodes, create_error_response


def verify_jwt_token(token: str) -> TokenData:
    """
    Verify JWT token and extract user data.

    Args:
        token: JWT token string

    Returns:
        TokenData with user_id and other claims

    Raises:
        HTTPException: 401 if token invalid or expired
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=create_error_response(
            "Could not validate credentials",
            ErrorCodes.INVALID_TOKEN
        ),
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # Decode JWT token
        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[settings.JWT_ALGORITHM]
        )

        # Extract user_id
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception

        # Check expiration
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp, tz=timezone.utc) < datetime.now(timezone.utc):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=create_error_response(
                    "Token has expired",
                    ErrorCodes.TOKEN_EXPIRED
                ),
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create TokenData
        token_data = TokenData(
            user_id=user_id,
            email=payload.get("email"),
            exp=datetime.fromtimestamp(exp, tz=timezone.utc) if exp else None
        )

        return token_data

    except JWTError:
        raise credentials_exception


def create_access_token(user_id: str, email: str) -> str:
    """
    Create JWT access token.

    Args:
        user_id: User's unique identifier
        email: User's email address

    Returns:
        Encoded JWT token string
    """
    from datetime import timedelta

    # Token expiration
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.JWT_EXPIRATION_MINUTES
    )

    # Create JWT payload
    payload = {
        "sub": user_id,  # Subject (user_id)
        "email": email,
        "exp": expire,
        "iat": datetime.now(timezone.utc)  # Issued at
    }

    # Encode token
    token = jwt.encode(
        payload,
        settings.JWT_SECRET,
        algorithm=settings.JWT_ALGORITHM
    )

    return token
