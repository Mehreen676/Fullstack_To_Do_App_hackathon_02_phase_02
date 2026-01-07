"""
Standardized error utilities for consistent API error responses.

Per API spec: All errors must include detail, code, and timestamp.
"""

from datetime import datetime
from typing import Any, Dict

from fastapi import HTTPException, status


# Error code constants
class ErrorCodes:
    """Standard error codes used across the application."""

    # Authentication errors
    UNAUTHORIZED = "UNAUTHORIZED"
    INVALID_TOKEN = "INVALID_TOKEN"
    TOKEN_EXPIRED = "TOKEN_EXPIRED"
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"

    # Resource errors
    TASK_NOT_FOUND = "TASK_NOT_FOUND"
    USER_NOT_FOUND = "USER_NOT_FOUND"

    # Validation errors
    VALIDATION_ERROR = "VALIDATION_ERROR"
    EMPTY_TITLE = "EMPTY_TITLE"
    INVALID_EMAIL = "INVALID_EMAIL"
    EMAIL_ALREADY_EXISTS = "EMAIL_ALREADY_EXISTS"

    # Server errors
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"
    DATABASE_ERROR = "DATABASE_ERROR"


def create_error_response(detail: str, code: str) -> Dict[str, Any]:
    """
    Create a standardized error response dictionary.

    Args:
        detail: Human-readable error message
        code: Machine-readable error code

    Returns:
        Dictionary with detail, code, and timestamp fields
    """
    return {
        "detail": detail,
        "code": code,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }


def raise_http_error(
    status_code: int,
    detail: str,
    code: str
) -> None:
    """
    Raise an HTTPException with standardized error response format.

    Args:
        status_code: HTTP status code (e.g., 404, 401, 500)
        detail: Human-readable error message
        code: Machine-readable error code from ErrorCodes

    Raises:
        HTTPException: With standardized error response as detail
    """
    error_response = create_error_response(detail, code)
    raise HTTPException(status_code=status_code, detail=error_response)


# Convenience functions for common errors
def raise_not_found(detail: str = "Resource not found", code: str = ErrorCodes.TASK_NOT_FOUND) -> None:
    """Raise a 404 Not Found error."""
    raise_http_error(status.HTTP_404_NOT_FOUND, detail, code)


def raise_unauthorized(detail: str = "Unauthorized access", code: str = ErrorCodes.UNAUTHORIZED) -> None:
    """Raise a 401 Unauthorized error."""
    raise_http_error(status.HTTP_401_UNAUTHORIZED, detail, code)


def raise_bad_request(detail: str = "Invalid request", code: str = ErrorCodes.VALIDATION_ERROR) -> None:
    """Raise a 400 Bad Request error."""
    raise_http_error(status.HTTP_400_BAD_REQUEST, detail, code)


def raise_server_error(detail: str = "Internal server error", code: str = ErrorCodes.INTERNAL_SERVER_ERROR) -> None:
    """Raise a 500 Internal Server Error."""
    raise_http_error(status.HTTP_500_INTERNAL_SERVER_ERROR, detail, code)
