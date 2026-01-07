"""
Task model for todo items.

Follows FR-011 through FR-018 from spec.
"""

from datetime import datetime
from enum import Enum
from typing import Optional
import uuid

from sqlmodel import Field, Relationship, SQLModel


class TaskStatus(str, Enum):
    """Task completion status."""
    INCOMPLETE = "incomplete"
    COMPLETED = "completed"


class TaskPriority(str, Enum):
    """Task priority levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Task(SQLModel, table=True):
    """
    Task model representing a todo item.

    Per FR-011: Each task belongs to exactly one user (user_id foreign key)
    Per FR-012: Tasks have title (required), description (optional)
    Per FR-013: Tasks have status (incomplete/completed)
    Per FR-014: Tasks can have priority (low/medium/high, optional)
    Per FR-015: Tasks can have due date (optional)
    Per FR-016: System tracks created_at timestamp
    Per FR-017: System tracks updated_at timestamp
    Per FR-018: User can only access their own tasks (enforced in queries)
    """
    __tablename__ = "tasks"

    # Primary key
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        nullable=False
    )

    # Foreign key to users table
    user_id: uuid.UUID = Field(
        foreign_key="users.id",
        nullable=False,
        index=True  # Index for query performance on WHERE user_id = ...
    )

    # Core task fields
    title: str = Field(
        nullable=False,
        max_length=500,
        description="Task title (required)"
    )

    description: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="Task description (optional)"
    )

    status: TaskStatus = Field(
        default=TaskStatus.INCOMPLETE,
        nullable=False,
        index=True,  # Index for filtering by status
        description="Task completion status"
    )

    priority: Optional[TaskPriority] = Field(
        default=None,
        index=True,  # Index for filtering by priority
        description="Task priority level (optional per FR-016)"
    )

    due_date: Optional[datetime] = Field(
        default=None,
        description="Task due date (optional)"
    )

    # Timestamps
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        nullable=False,
        description="Task creation timestamp"
    )

    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        nullable=False,
        description="Task last update timestamp"
    )

    # SQLModel will automatically create the relationship when we query
    # We don't define the Relationship here to avoid circular imports
    # The relationship is implicit through the foreign_key
