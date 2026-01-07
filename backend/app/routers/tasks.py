"""
Task API router with CRUD endpoints.

All endpoints require JWT authentication and enforce user isolation.
"""

from typing import Optional
import uuid

from fastapi import APIRouter, Depends, Query, status

from app.dependencies import CurrentUser, DatabaseSession
from app.schemas.task import (
    TaskCreate,
    TaskUpdate,
    TaskResponse,
    TaskListResponse
)
from app.models.task import TaskStatus, TaskPriority
from app.services import task_service


router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)


@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Create a new todo task for the authenticated user"
)
async def create_task(
    task_data: TaskCreate,
    current_user: CurrentUser,
    db: DatabaseSession
):
    """
    Create a new task.

    Per US1: User can create new todo tasks with title and optional description.
    Per FR-011: Task belongs to authenticated user (user_id from JWT).
    Per FR-018: User isolation enforced by extracting user_id from JWT token.

    **Authentication required**: Bearer JWT token in Authorization header.
    """
    task = await task_service.create_task(
        db=db,
        user_id=current_user.user_id,
        task_data=task_data
    )
    return task


@router.get(
    "",
    response_model=TaskListResponse,
    summary="Get all tasks",
    description="Get all tasks for the authenticated user with optional filtering"
)
async def get_tasks(
    current_user: CurrentUser,
    db: DatabaseSession,
    status: Optional[TaskStatus] = Query(
        default=None,
        description="Filter by task status (incomplete/completed)"
    ),
    priority: Optional[TaskPriority] = Query(
        default=None,
        description="Filter by task priority (low/medium/high)"
    ),
    skip: int = Query(
        default=0,
        ge=0,
        description="Number of records to skip for pagination"
    ),
    limit: int = Query(
        default=100,
        ge=1,
        le=100,
        description="Maximum number of records to return"
    )
):
    """
    Get all tasks for the authenticated user.

    Per US2: User can view all their tasks in a list.
    Per FR-018: Only returns tasks belonging to the authenticated user.
    Per FR-019: Supports filtering by status.
    Per FR-020: Supports filtering by priority.

    **Authentication required**: Bearer JWT token in Authorization header.
    """
    tasks, total = await task_service.get_tasks(
        db=db,
        user_id=current_user.user_id,
        status_filter=status,
        priority_filter=priority,
        skip=skip,
        limit=limit
    )

    return TaskListResponse(
        tasks=[TaskResponse.model_validate(task) for task in tasks],
        total=total,
        skip=skip,
        limit=limit,
        has_more=(skip + len(tasks)) < total
    )


@router.get(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Get a single task",
    description="Get a specific task by ID for the authenticated user"
)
async def get_task(
    task_id: uuid.UUID,
    current_user: CurrentUser,
    db: DatabaseSession
):
    """
    Get a single task by ID.

    Per FR-018: Only returns task if it belongs to the authenticated user.

    **Authentication required**: Bearer JWT token in Authorization header.

    Raises:
        404: Task not found or user doesn't have permission
    """
    task = await task_service.get_task_by_id(
        db=db,
        user_id=current_user.user_id,
        task_id=task_id
    )
    return task


@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Update a task",
    description="Update an existing task for the authenticated user"
)
async def update_task(
    task_id: uuid.UUID,
    task_data: TaskUpdate,
    current_user: CurrentUser,
    db: DatabaseSession
):
    """
    Update an existing task.

    Per US3: User can update task fields.
    Per FR-013: User can mark task as completed or incomplete.
    Per FR-017: System automatically updates updated_at timestamp.
    Per FR-018: Only updates task if it belongs to the authenticated user.

    **Authentication required**: Bearer JWT token in Authorization header.

    Raises:
        404: Task not found or user doesn't have permission
    """
    task = await task_service.update_task(
        db=db,
        user_id=current_user.user_id,
        task_id=task_id,
        task_data=task_data
    )
    return task


@router.patch(
    "/{task_id}/status",
    response_model=TaskResponse,
    summary="Toggle task status",
    description="Quick toggle between incomplete and completed status"
)
async def toggle_task_status(
    task_id: uuid.UUID,
    current_user: CurrentUser,
    db: DatabaseSession
):
    """
    Toggle task completion status.

    Quick action endpoint for toggling status without sending full update payload.
    Toggles between incomplete ↔ completed.

    Per FR-013: User can mark task as completed or incomplete.
    Per FR-017: System automatically updates updated_at timestamp.
    Per FR-018: Only toggles task if it belongs to the authenticated user.

    **Authentication required**: Bearer JWT token in Authorization header.

    Raises:
        404: Task not found or user doesn't have permission
    """
    task = await task_service.toggle_task_status(
        db=db,
        user_id=current_user.user_id,
        task_id=task_id
    )
    return task


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Delete a task for the authenticated user"
)
async def delete_task(
    task_id: uuid.UUID,
    current_user: CurrentUser,
    db: DatabaseSession
):
    """
    Delete a task.

    Per US4: User can delete tasks.
    Per FR-018: Only deletes task if it belongs to the authenticated user.

    **Authentication required**: Bearer JWT token in Authorization header.

    Raises:
        404: Task not found or user doesn't have permission
    """
    await task_service.delete_task(
        db=db,
        user_id=current_user.user_id,
        task_id=task_id
    )
    return None
