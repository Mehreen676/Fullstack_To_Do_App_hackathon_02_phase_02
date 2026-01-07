"""
Standardized error response schemas.

Per API spec: All error responses must include detail, code, and timestamp.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ErrorResponse(BaseModel):
    """
    Standardized error response format for all API errors.

    Ensures consistent error handling across all endpoints.
    """
    detail: str = Field(..., description="Human-readable error message")
    code: str = Field(..., description="Machine-readable error code")
    timestamp: datetime = Field(..., description="When the error occurred (ISO 8601)")

    model_config = {
        "json_schema_extra": {
            "example": {
                "detail": "Task not found or you don't have permission to access it",
                "code": "TASK_NOT_FOUND",
                "timestamp": "2026-01-07T10:30:00Z"
            }
        }
    }


class ValidationErrorDetail(BaseModel):
    """Detail for validation errors."""
    field: str = Field(..., description="Field that failed validation")
    message: str = Field(..., description="Validation error message")


class ValidationErrorResponse(BaseModel):
    """
    Error response for validation failures.

    Extends standard error format with field-specific details.
    """
    detail: str = Field(..., description="General validation error message")
    code: str = Field(default="VALIDATION_ERROR", description="Error code")
    timestamp: datetime = Field(..., description="When the error occurred")
    errors: list[ValidationErrorDetail] = Field(..., description="Field-specific validation errors")

    model_config = {
        "json_schema_extra": {
            "example": {
                "detail": "Validation failed for one or more fields",
                "code": "VALIDATION_ERROR",
                "timestamp": "2026-01-07T10:30:00Z",
                "errors": [
                    {"field": "title", "message": "Title cannot be empty"},
                    {"field": "email", "message": "Invalid email format"}
                ]
            }
        }
    }
