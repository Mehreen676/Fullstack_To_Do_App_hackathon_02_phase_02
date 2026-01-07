"""
Integration tests for task CRUD endpoints.

Tests all task operations with JWT authentication and user isolation.
"""

import pytest
from fastapi.testclient import TestClient
from datetime import datetime, timedelta
import uuid

from app.main import app
from app.middleware.jwt_middleware import create_access_token


# Test client
client = TestClient(app)


# Test fixtures
@pytest.fixture
def test_user_1():
    """First test user."""
    return {
        "user_id": str(uuid.uuid4()),
        "email": "user1@example.com"
    }


@pytest.fixture
def test_user_2():
    """Second test user for isolation testing."""
    return {
        "user_id": str(uuid.uuid4()),
        "email": "user2@example.com"
    }


@pytest.fixture
def auth_token_user_1(test_user_1):
    """JWT token for user 1."""
    return create_access_token(
        user_id=test_user_1["user_id"],
        email=test_user_1["email"]
    )


@pytest.fixture
def auth_token_user_2(test_user_2):
    """JWT token for user 2."""
    return create_access_token(
        user_id=test_user_2["user_id"],
        email=test_user_2["email"]
    )


@pytest.fixture
def auth_headers_user_1(auth_token_user_1):
    """Authorization headers for user 1."""
    return {"Authorization": f"Bearer {auth_token_user_1}"}


@pytest.fixture
def auth_headers_user_2(auth_token_user_2):
    """Authorization headers for user 2."""
    return {"Authorization": f"Bearer {auth_token_user_2}"}


class TestTaskCreation:
    """Tests for POST /api/tasks (Create Task)."""

    def test_create_task_success(self, auth_headers_user_1):
        """Test creating a task with valid data."""
        task_data = {
            "title": "Test Task",
            "description": "This is a test task",
            "priority": "high",
            "due_date": (datetime.now() + timedelta(days=7)).isoformat()
        }

        response = client.post(
            "/api/tasks",
            json=task_data,
            headers=auth_headers_user_1
        )

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert data["priority"] == task_data["priority"]
        assert data["status"] == "incomplete"
        assert "id" in data
        assert "user_id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_task_minimal(self, auth_headers_user_1):
        """Test creating a task with only required fields."""
        task_data = {"title": "Minimal Task"}

        response = client.post(
            "/api/tasks",
            json=task_data,
            headers=auth_headers_user_1
        )

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] is None
        assert data["priority"] is None
        assert data["due_date"] is None
        assert data["status"] == "incomplete"

    def test_create_task_without_auth(self):
        """Test creating a task without authentication."""
        task_data = {"title": "Test Task"}

        response = client.post("/api/tasks", json=task_data)

        assert response.status_code == 401

    def test_create_task_invalid_data(self, auth_headers_user_1):
        """Test creating a task with invalid data."""
        task_data = {"title": ""}  # Empty title

        response = client.post(
            "/api/tasks",
            json=task_data,
            headers=auth_headers_user_1
        )

        assert response.status_code == 422  # Validation error


class TestTaskRetrieval:
    """Tests for GET /api/tasks (List Tasks) and GET /api/tasks/{id} (Get Task)."""

    def test_get_tasks_empty(self, auth_headers_user_1):
        """Test getting tasks when user has no tasks."""
        response = client.get("/api/tasks", headers=auth_headers_user_1)

        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 0
        assert data["tasks"] == []

    def test_get_tasks_with_data(self, auth_headers_user_1):
        """Test getting tasks when user has tasks."""
        # Create some tasks
        for i in range(3):
            client.post(
                "/api/tasks",
                json={"title": f"Task {i}"},
                headers=auth_headers_user_1
            )

        response = client.get("/api/tasks", headers=auth_headers_user_1)

        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 3
        assert len(data["tasks"]) == 3

    def test_get_tasks_filter_by_status(self, auth_headers_user_1):
        """Test filtering tasks by status."""
        # Create incomplete and completed tasks
        response1 = client.post(
            "/api/tasks",
            json={"title": "Incomplete Task"},
            headers=auth_headers_user_1
        )
        task_id = response1.json()["id"]

        client.post(
            "/api/tasks",
            json={"title": "Another Incomplete Task"},
            headers=auth_headers_user_1
        )

        # Mark one as completed
        client.put(
            f"/api/tasks/{task_id}",
            json={"status": "completed"},
            headers=auth_headers_user_1
        )

        # Filter by incomplete
        response = client.get(
            "/api/tasks?status=incomplete",
            headers=auth_headers_user_1
        )

        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert all(task["status"] == "incomplete" for task in data["tasks"])

    def test_get_tasks_filter_by_priority(self, auth_headers_user_1):
        """Test filtering tasks by priority."""
        # Create tasks with different priorities
        client.post(
            "/api/tasks",
            json={"title": "High Priority", "priority": "high"},
            headers=auth_headers_user_1
        )
        client.post(
            "/api/tasks",
            json={"title": "Low Priority", "priority": "low"},
            headers=auth_headers_user_1
        )

        # Filter by high priority
        response = client.get(
            "/api/tasks?priority=high",
            headers=auth_headers_user_1
        )

        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert data["tasks"][0]["priority"] == "high"

    def test_get_task_by_id(self, auth_headers_user_1):
        """Test getting a single task by ID."""
        # Create a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "Specific Task"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]

        # Get the task
        response = client.get(
            f"/api/tasks/{task_id}",
            headers=auth_headers_user_1
        )

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == "Specific Task"

    def test_get_task_not_found(self, auth_headers_user_1):
        """Test getting a task that doesn't exist."""
        fake_id = str(uuid.uuid4())

        response = client.get(
            f"/api/tasks/{fake_id}",
            headers=auth_headers_user_1
        )

        assert response.status_code == 404

    def test_user_isolation(self, auth_headers_user_1, auth_headers_user_2):
        """Test that users can only see their own tasks."""
        # User 1 creates a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "User 1 Task"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]

        # User 2 tries to access it
        response = client.get(
            f"/api/tasks/{task_id}",
            headers=auth_headers_user_2
        )

        assert response.status_code == 404  # User 2 can't see User 1's task

    def test_get_tasks_without_auth(self):
        """Test getting tasks without authentication."""
        response = client.get("/api/tasks")

        assert response.status_code == 401


class TestTaskUpdate:
    """Tests for PUT /api/tasks/{id} (Update Task)."""

    def test_update_task_success(self, auth_headers_user_1):
        """Test updating a task with valid data."""
        # Create a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "Original Title"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]

        # Update the task
        update_data = {
            "title": "Updated Title",
            "description": "New description",
            "status": "completed",
            "priority": "high"
        }

        response = client.put(
            f"/api/tasks/{task_id}",
            json=update_data,
            headers=auth_headers_user_1
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == update_data["title"]
        assert data["description"] == update_data["description"]
        assert data["status"] == update_data["status"]
        assert data["priority"] == update_data["priority"]
        assert data["updated_at"] != data["created_at"]  # Timestamp updated

    def test_update_task_partial(self, auth_headers_user_1):
        """Test partial update (only some fields)."""
        # Create a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "Original Title", "priority": "low"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]
        original_title = create_response.json()["title"]

        # Update only status
        update_data = {"status": "completed"}

        response = client.put(
            f"/api/tasks/{task_id}",
            json=update_data,
            headers=auth_headers_user_1
        )

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "completed"
        assert data["title"] == original_title  # Title unchanged
        assert data["priority"] == "low"  # Priority unchanged

    def test_update_task_not_found(self, auth_headers_user_1):
        """Test updating a task that doesn't exist."""
        fake_id = str(uuid.uuid4())

        response = client.put(
            f"/api/tasks/{fake_id}",
            json={"status": "completed"},
            headers=auth_headers_user_1
        )

        assert response.status_code == 404

    def test_update_task_user_isolation(self, auth_headers_user_1, auth_headers_user_2):
        """Test that users can only update their own tasks."""
        # User 1 creates a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "User 1 Task"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]

        # User 2 tries to update it
        response = client.put(
            f"/api/tasks/{task_id}",
            json={"status": "completed"},
            headers=auth_headers_user_2
        )

        assert response.status_code == 404  # User 2 can't update User 1's task

    def test_update_task_without_auth(self):
        """Test updating a task without authentication."""
        fake_id = str(uuid.uuid4())

        response = client.put(
            f"/api/tasks/{fake_id}",
            json={"status": "completed"}
        )

        assert response.status_code == 401


class TestTaskDeletion:
    """Tests for DELETE /api/tasks/{id} (Delete Task)."""

    def test_delete_task_success(self, auth_headers_user_1):
        """Test deleting a task successfully."""
        # Create a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "Task to Delete"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]

        # Delete the task
        response = client.delete(
            f"/api/tasks/{task_id}",
            headers=auth_headers_user_1
        )

        assert response.status_code == 204

        # Verify it's deleted
        get_response = client.get(
            f"/api/tasks/{task_id}",
            headers=auth_headers_user_1
        )
        assert get_response.status_code == 404

    def test_delete_task_not_found(self, auth_headers_user_1):
        """Test deleting a task that doesn't exist."""
        fake_id = str(uuid.uuid4())

        response = client.delete(
            f"/api/tasks/{fake_id}",
            headers=auth_headers_user_1
        )

        assert response.status_code == 404

    def test_delete_task_user_isolation(self, auth_headers_user_1, auth_headers_user_2):
        """Test that users can only delete their own tasks."""
        # User 1 creates a task
        create_response = client.post(
            "/api/tasks",
            json={"title": "User 1 Task"},
            headers=auth_headers_user_1
        )
        task_id = create_response.json()["id"]

        # User 2 tries to delete it
        response = client.delete(
            f"/api/tasks/{task_id}",
            headers=auth_headers_user_2
        )

        assert response.status_code == 404  # User 2 can't delete User 1's task

        # Verify task still exists for User 1
        get_response = client.get(
            f"/api/tasks/{task_id}",
            headers=auth_headers_user_1
        )
        assert get_response.status_code == 200

    def test_delete_task_without_auth(self):
        """Test deleting a task without authentication."""
        fake_id = str(uuid.uuid4())

        response = client.delete(f"/api/tasks/{fake_id}")

        assert response.status_code == 401
