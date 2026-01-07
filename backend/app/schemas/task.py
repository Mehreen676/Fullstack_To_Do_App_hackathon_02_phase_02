"""
Task schemas for API requests and responses.

Separate from models.task.Task (SQLModel) which is for database.
These Pydantic schemas are for API validation and serialization.
"""

from datetime import datetime
from typing import Optional
import uuid

from pydantic import BaseModel, Field, ConfigDict

from app.models.task import TaskStatus, TaskPriority


class TaskCreate(BaseModel):
    """
    Schema for creating a new task.

    Per FR-012: Title is required, description is optional.
    Per FR-014: Priority is optional.
    Per FR-015: Due date is optional.

    Note: user_id is NOT in this schema - it's extracted from JWT token.
    Note: status defaults to "incomplete" in the database.
    """
    title: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="Task title (required)"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="Task description (optional)"
    )
    priority: Optional[TaskPriority] = Field(
        default=None,
        description="Task priority: low, medium, or high (optional per FR-016)"
    )
    due_date: Optional[datetime] = Field(
        default=None,
        description="Task due date in ISO format (optional)"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Complete project documentation",
                "description": "Write comprehensive docs for the new feature",
                "due_date": "2026-01-15T17:00:00Z"
            }
        }
    )


class TaskUpdate(BaseModel):
    """
    Schema for updating an existing task.

    All fields are optional - only provided fields will be updated.
    Per FR-013: Status can be updated to "completed" or back to "incomplete".
    """
    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=500,
        description="Task title"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="Task description"
    )
    status: Optional[TaskStatus] = Field(
        default=None,
        description="Task status: incomplete or completed"
    )
    priority: Optional[TaskPriority] = Field(
        default=None,
        description="Task priority: low, medium, or high"
    )
    due_date: Optional[datetime] = Field(
        default=None,
        description="Task due date in ISO format"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": "completed",
                "priority": "medium"
            }
        }
    )


class TaskResponse(BaseModel):
    """
    Schema for task responses from the API.

    Includes all task fields including system-generated ones.
    Per FR-016, FR-017: Includes created_at and updated_at timestamps.
    """
    id: uuid.UUID = Field(..., description="Task unique identifier")
    user_id: uuid.UUID = Field(..., description="Owner user ID")
    title: str = Field(..., description="Task title")
    description: Optional[str] = Field(None, description="Task description")
    status: TaskStatus = Field(..., description="Task status")
    priority: Optional[TaskPriority] = Field(None, description="Task priority")
    due_date: Optional[datetime] = Field(None, description="Task due date")
    created_at: datetime = Field(..., description="Task creation timestamp")
    updated_at: datetime = Field(..., description="Task last update timestamp")

    model_config = ConfigDict(
        from_attributes=True,  # Allows creating from SQLModel instances
        json_schema_extra={
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "user_id": "987fcdeb-51a2-43e8-b9f5-a1234567890a",
                "title": "Complete project documentation",
                "description": "Write comprehensive docs for the new feature",
                "status": "incomplete",
                "priority": "high",
                "due_date": "2026-01-15T17:00:00Z",
                "created_at": "2026-01-07T10:30:00Z",
                "updated_at": "2026-01-07T10:30:00Z"
            }
        }
    )


class TaskListResponse(BaseModel):
    """
    Schema for paginated list of tasks.

    Used when returning multiple tasks with pagination metadata.
    """
    tasks: list[TaskResponse] = Field(..., description="List of tasks")
    total: int = Field(..., description="Total number of tasks matching filters")
    skip: int = Field(..., description="Number of records skipped (offset)")
    limit: int = Field(..., description="Maximum number of records returned")
    has_more: bool = Field(..., description="Whether more records are available")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "tasks": [],
                "total": 25,
                "skip": 0,
                "limit": 10,
                "has_more": True
            }
        }
    )
