"""
Authentication router with JWT-based login and signup.

Implements user registration and authentication per FR-007, FR-008, FR-009.
"""
from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from ..dependencies import DatabaseSession, CurrentUser
from ..schemas.auth import LoginRequest, SignupRequest, TokenResponse
from ..middleware.jwt_middleware import create_access_token
from ..models.user import User
from ..utils.security import hash_password, verify_password
from ..utils.errors import ErrorCodes, create_error_response

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def signup(
    user_data: SignupRequest,
    db: DatabaseSession
):
    """
    User registration endpoint.

    Creates new user account and returns JWT token.
    Per FR-007: System MUST authenticate users before allowing task operations.

    Args:
        user_data: Email, password, and optional name
        db: Database session

    Returns:
        TokenResponse with JWT token

    Raises:
        400: Email already registered
        422: Invalid input data
    """
    # Check if user already exists
    existing_user = db.exec(
        select(User).where(User.email == user_data.email)
    ).first()

    if existing_user:
        error_response = create_error_response(
            "Email already registered",
            ErrorCodes.EMAIL_ALREADY_EXISTS
        )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_response
        )

    # Hash password
    password_hash = hash_password(user_data.password)

    # Create new user
    new_user = User(
        email=user_data.email,
        password_hash=password_hash,
        name=user_data.name
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Generate JWT token
    access_token = create_access_token(
        user_id=str(new_user.id),
        email=new_user.email
    )

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=1440 * 60  # 24 hours in seconds
    )


@router.post("/login", response_model=TokenResponse)
async def login(
    credentials: LoginRequest,
    db: DatabaseSession
):
    """
    User login endpoint.

    Verifies credentials and returns JWT token.
    Per FR-008: System MUST validate user identity using JWT tokens.
    Per FR-009: System MUST return 401 if no valid authentication.

    Args:
        credentials: Email and password
        db: Database session

    Returns:
        TokenResponse with JWT token

    Raises:
        401: Invalid credentials
    """
    # Find user by email
    user = db.exec(
        select(User).where(User.email == credentials.email)
    ).first()

    # Verify user exists and password matches
    if not user or not verify_password(credentials.password, user.password_hash):
        error_response = create_error_response(
            "Invalid email or password",
            ErrorCodes.INVALID_CREDENTIALS
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=error_response,
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Generate JWT token
    access_token = create_access_token(
        user_id=str(user.id),
        email=user.email
    )

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=1440 * 60  # 24 hours in seconds
    )


@router.post("/logout")
async def logout(current_user: CurrentUser):
    """
    User logout endpoint.

    Note: JWT tokens are stateless. Actual logout handled client-side by removing token.

    Args:
        current_user: Authenticated user from JWT

    Returns:
        Success message
    """
    return {
        "message": "Logged out successfully",
        "user_id": current_user.user_id
    }


@router.get("/me")
async def get_current_user_info(current_user: CurrentUser):
    """
    Get current authenticated user information.

    Demonstrates JWT authentication working correctly.
    Per FR-008: Validates user identity on every request.

    Args:
        current_user: Authenticated user from JWT

    Returns:
        User information from JWT token
    """
    return {
        "user_id": current_user.user_id,
        "email": current_user.email,
        "token_expires": current_user.exp
    }
