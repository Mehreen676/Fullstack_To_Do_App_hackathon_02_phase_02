"""
Task service layer with business logic.

Enforces user isolation per FR-018: Users can only access their own tasks.
All queries filter by user_id extracted from JWT token.
"""

from datetime import datetime
from typing import Optional
import uuid

from sqlmodel import Session, select, func
from fastapi import HTTPException, status

from app.models.task import Task, TaskStatus, TaskPriority
from app.schemas.task import TaskCreate, TaskUpdate
from app.utils.sanitization import sanitize_task_input
from app.utils.errors import (
    ErrorCodes,
    raise_not_found,
    raise_server_error,
    create_error_response
)


async def create_task(
    db: Session,
    user_id: str,
    task_data: TaskCreate
) -> Task:
    """
    Create a new task for the authenticated user.

    Per FR-011: Task belongs to exactly one user (user_id from JWT).
    Per FR-012: Title is required, description is optional.
    Per FR-016: System sets created_at timestamp.

    Args:
        db: Database session
        user_id: User ID from JWT token (enforces user isolation)
        task_data: Task creation data

    Returns:
        Created task

    Raises:
        HTTPException: If validation fails or database error occurs
    """
    try:
        # Sanitize user input to prevent XSS attacks (FR-025)
        sanitized_title, sanitized_description = sanitize_task_input(
            task_data.title,
            task_data.description
        )

        # Create task with user_id from JWT (never trust client input)
        task = Task(
            user_id=uuid.UUID(user_id),
            title=sanitized_title,
            description=sanitized_description,
            priority=task_data.priority,
            due_date=task_data.due_date,
            status=TaskStatus.INCOMPLETE,  # Default per FR-013
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )

        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    except Exception as e:
        db.rollback()
        error_detail = f"Failed to create task: {str(e)}"
        error_response = create_error_response(error_detail, ErrorCodes.DATABASE_ERROR)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_response
        )


async def get_tasks(
    db: Session,
    user_id: str,
    status_filter: Optional[TaskStatus] = None,
    priority_filter: Optional[TaskPriority] = None,
    skip: int = 0,
    limit: int = 100
) -> tuple[list[Task], int]:
    """
    Get all tasks for the authenticated user with optional filtering.

    Per FR-018: Only returns tasks belonging to the authenticated user.
    Per FR-019: Supports filtering by status.
    Per FR-020: Supports filtering by priority.

    Args:
        db: Database session
        user_id: User ID from JWT token (enforces user isolation)
        status_filter: Optional status filter (incomplete/completed)
        priority_filter: Optional priority filter (low/medium/high)
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return

    Returns:
        Tuple of (list of tasks, total count)
    """
    try:
        # Base query with user isolation
        query = select(Task).where(Task.user_id == uuid.UUID(user_id))

        # Apply filters if provided
        if status_filter:
            query = query.where(Task.status == status_filter)

        if priority_filter:
            query = query.where(Task.priority == priority_filter)

        # Get total count before pagination
        count_query = select(func.count()).select_from(query.subquery())
        total = db.exec(count_query).one()

        # Apply pagination and ordering
        query = query.order_by(Task.created_at.desc())
        query = query.offset(skip).limit(limit)

        # Execute query
        tasks = db.exec(query).all()

        return list(tasks), total

    except Exception as e:
        error_detail = f"Failed to fetch tasks: {str(e)}"
        error_response = create_error_response(error_detail, ErrorCodes.DATABASE_ERROR)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_response
        )


async def get_task_by_id(
    db: Session,
    user_id: str,
    task_id: uuid.UUID
) -> Task:
    """
    Get a single task by ID for the authenticated user.

    Per FR-018: Only returns task if it belongs to the authenticated user.

    Args:
        db: Database session
        user_id: User ID from JWT token (enforces user isolation)
        task_id: Task ID to retrieve

    Returns:
        Task if found and belongs to user

    Raises:
        HTTPException: 404 if task not found or doesn't belong to user
    """
    try:
        # Query with user isolation
        query = select(Task).where(
            Task.id == task_id,
            Task.user_id == uuid.UUID(user_id)
        )

        task = db.exec(query).first()

        if not task:
            error_response = create_error_response(
                "Task not found or you don't have permission to access it",
                ErrorCodes.TASK_NOT_FOUND
            )
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_response
            )

        return task

    except HTTPException:
        raise
    except Exception as e:
        error_detail = f"Failed to fetch task: {str(e)}"
        error_response = create_error_response(error_detail, ErrorCodes.DATABASE_ERROR)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_response
        )


async def update_task(
    db: Session,
    user_id: str,
    task_id: uuid.UUID,
    task_data: TaskUpdate
) -> Task:
    """
    Update an existing task for the authenticated user.

    Per FR-018: Only updates task if it belongs to the authenticated user.
    Per FR-017: System updates updated_at timestamp.

    Args:
        db: Database session
        user_id: User ID from JWT token (enforces user isolation)
        task_id: Task ID to update
        task_data: Task update data (only provided fields are updated)

    Returns:
        Updated task

    Raises:
        HTTPException: 404 if task not found or doesn't belong to user
    """
    try:
        # Fetch task with user isolation
        task = await get_task_by_id(db, user_id, task_id)

        # Update only provided fields (partial update)
        update_data = task_data.model_dump(exclude_unset=True)

        # Sanitize text fields to prevent XSS (FR-025)
        if "title" in update_data:
            from app.utils.sanitization import sanitize_string
            update_data["title"] = sanitize_string(update_data["title"])

        if "description" in update_data:
            from app.utils.sanitization import sanitize_string
            update_data["description"] = sanitize_string(update_data["description"])

        for field, value in update_data.items():
            setattr(task, field, value)

        # Update timestamp per FR-017
        task.updated_at = datetime.utcnow()

        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        error_detail = f"Failed to update task: {str(e)}"
        error_response = create_error_response(error_detail, ErrorCodes.DATABASE_ERROR)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_response
        )


async def delete_task(
    db: Session,
    user_id: str,
    task_id: uuid.UUID
) -> None:
    """
    Delete a task for the authenticated user.

    Per FR-018: Only deletes task if it belongs to the authenticated user.

    Args:
        db: Database session
        user_id: User ID from JWT token (enforces user isolation)
        task_id: Task ID to delete

    Raises:
        HTTPException: 404 if task not found or doesn't belong to user
    """
    try:
        # Fetch task with user isolation
        task = await get_task_by_id(db, user_id, task_id)

        db.delete(task)
        db.commit()

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        error_detail = f"Failed to delete task: {str(e)}"
        error_response = create_error_response(error_detail, ErrorCodes.DATABASE_ERROR)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_response
        )


async def toggle_task_status(
    db: Session,
    user_id: str,
    task_id: uuid.UUID
) -> Task:
    """
    Toggle task completion status (incomplete ↔ completed).

    Quick action for marking tasks complete/incomplete without full update.
    Per FR-013: Task status can be toggled between incomplete and completed.
    Per FR-017: System updates updated_at timestamp.

    Args:
        db: Database session
        user_id: User ID from JWT token (enforces user isolation)
        task_id: Task ID to toggle

    Returns:
        Updated task with toggled status

    Raises:
        HTTPException: 404 if task not found or doesn't belong to user
    """
    try:
        # Fetch task with user isolation
        task = await get_task_by_id(db, user_id, task_id)

        # Toggle status
        task.status = (
            TaskStatus.COMPLETED
            if task.status == TaskStatus.INCOMPLETE
            else TaskStatus.INCOMPLETE
        )

        # Update timestamp per FR-017
        task.updated_at = datetime.utcnow()

        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        error_detail = f"Failed to toggle task status: {str(e)}"
        error_response = create_error_response(error_detail, ErrorCodes.DATABASE_ERROR)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_response
        )
