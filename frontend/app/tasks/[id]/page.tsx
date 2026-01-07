/**
 * Task Detail page - View and edit a specific task.
 *
 * Per US3: User can update task fields including marking as complete.
 * Per US4: User can delete tasks.
 */

"use client";

import { useState, useEffect } from "react";
import { useRouter, useParams } from "next/navigation";
import Card from "@/components/ui/Card";
import Button from "@/components/ui/Button";
import Modal from "@/components/ui/Modal";
import TaskForm from "@/components/tasks/TaskForm";
import { Task, TaskCreateInput, TaskUpdateInput } from "@/lib/types";
import { api } from "@/lib/api";

export default function TaskDetailPage() {
  const router = useRouter();
  const params = useParams();
  const taskId = params.id as string;

  const [task, setTask] = useState<Task | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isEditing, setIsEditing] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);
  const [showDeleteModal, setShowDeleteModal] = useState(false);
  const [error, setError] = useState<string | null>(null);

  /**
   * Fetch task details from API.
   *
   * Per FR-018: Only fetches if task belongs to authenticated user.
   */
  const fetchTask = async () => {
    setIsLoading(true);
    setError(null);

    try {
      const response = await api.get<Task>(`/tasks/${taskId}`);
      setTask(response);
    } catch (err: any) {
      if (err.status === 404) {
        setError("Task not found or you don't have permission to access it");
      } else {
        setError(err.message || "Failed to load task");
      }
    } finally {
      setIsLoading(false);
    }
  };

  /**
   * Load task on mount.
   */
  useEffect(() => {
    fetchTask();
  }, [taskId]);

  /**
   * Handle task update.
   *
   * Per US3: User can update task fields.
   * Per FR-017: System updates updated_at timestamp.
   */
  const handleUpdateTask = async (data: TaskCreateInput) => {
    try {
      const updateData: TaskUpdateInput = {
        title: data.title,
        description: data.description,
        priority: data.priority,
        due_date: data.due_date
      };

      const response = await api.put<Task>(`/tasks/${taskId}`, updateData);
      setTask(response);
      setIsEditing(false);
    } catch (err: any) {
      throw err; // TaskForm will display the error
    }
  };

  /**
   * Toggle task completion status.
   *
   * Per FR-013: User can mark task as completed or incomplete.
   */
  const handleToggleComplete = async () => {
    if (!task) return;

    try {
      const newStatus = task.status === "completed" ? "incomplete" : "completed";

      const response = await api.put<Task>(`/tasks/${taskId}`, {
        status: newStatus
      });

      setTask(response);
    } catch (err: any) {
      setError(err.message || "Failed to update task status");
    }
  };

  /**
   * Handle task deletion.
   *
   * Per US4: User can delete tasks.
   * Per FR-018: Only deletes if task belongs to authenticated user.
   */
  const handleDeleteTask = async () => {
    setIsDeleting(true);

    try {
      await api.delete(`/tasks/${taskId}`);
      router.push("/tasks");
    } catch (err: any) {
      setError(err.message || "Failed to delete task");
      setIsDeleting(false);
      setShowDeleteModal(false);
    }
  };

  /**
   * Handle cancel editing.
   */
  const handleCancelEdit = () => {
    setIsEditing(false);
  };

  /**
   * Handle back to list.
   */
  const handleBackToList = () => {
    router.push("/tasks");
  };

  // Loading state
  if (isLoading) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="flex justify-center items-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
        </div>
      </div>
    );
  }

  // Error state
  if (error && !task) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-2xl mx-auto">
          <div className="p-4 bg-red-50 border border-red-200 rounded-md">
            <p className="text-sm text-red-600">{error}</p>
          </div>
          <Button variant="secondary" onClick={handleBackToList} className="mt-4">
            Back to Tasks
          </Button>
        </div>
      </div>
    );
  }

  if (!task) {
    return null;
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-2xl mx-auto">
        {/* Header */}
        <div className="flex items-center gap-4 mb-8">
          <Button variant="secondary" size="sm" onClick={handleBackToList}>
            ← Back
          </Button>
          <h1 className="text-3xl font-bold text-gray-900">Task Details</h1>
        </div>

        {error && (
          <div className="p-4 bg-red-50 border border-red-200 rounded-md mb-6">
            <p className="text-sm text-red-600">{error}</p>
          </div>
        )}

        {/* Edit Mode */}
        {isEditing ? (
          <Card variant="default">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              Edit Task
            </h2>
            <TaskForm
              initialData={task}
              onSubmit={handleUpdateTask}
              onCancel={handleCancelEdit}
              submitLabel="Save Changes"
            />
          </Card>
        ) : (
          /* View Mode */
          <Card variant="default">
            {/* Task Header */}
            <div className="flex items-start justify-between mb-4">
              <div>
                <h2
                  className={`text-2xl font-bold mb-2 ${
                    task.status === "completed"
                      ? "line-through text-gray-500"
                      : "text-gray-900"
                  }`}
                >
                  {task.title}
                </h2>

                {/* Metadata */}
                <div className="flex flex-wrap gap-3 text-sm">
                  {/* Status Badge */}
                  <span
                    className={`px-2 py-1 text-xs font-medium rounded-full border ${
                      task.status === "completed"
                        ? "bg-green-100 text-green-800 border-green-200"
                        : "bg-blue-100 text-blue-800 border-blue-200"
                    }`}
                  >
                    {task.status}
                  </span>

                  {/* Priority Badge */}
                  {task.priority && (
                    <span
                      className={`px-2 py-1 text-xs font-medium rounded border ${
                        task.priority === "high"
                          ? "bg-red-100 text-red-800 border-red-200"
                          : task.priority === "medium"
                          ? "bg-yellow-100 text-yellow-800 border-yellow-200"
                          : "bg-green-100 text-green-800 border-green-200"
                      }`}
                    >
                      {task.priority}
                    </span>
                  )}
                </div>
              </div>
            </div>

            {/* Description */}
            {task.description && (
              <div className="mb-6">
                <h3 className="text-sm font-medium text-gray-700 mb-2">
                  Description
                </h3>
                <p className="text-gray-600 whitespace-pre-wrap">
                  {task.description}
                </p>
              </div>
            )}

            {/* Due Date */}
            {task.due_date && (
              <div className="mb-6">
                <h3 className="text-sm font-medium text-gray-700 mb-1">
                  Due Date
                </h3>
                <p className="text-gray-600">
                  {new Date(task.due_date).toLocaleString()}
                </p>
              </div>
            )}

            {/* Timestamps */}
            <div className="border-t pt-4 mt-6 text-xs text-gray-500">
              <p>Created: {new Date(task.created_at).toLocaleString()}</p>
              <p>Updated: {new Date(task.updated_at).toLocaleString()}</p>
            </div>

            {/* Actions */}
            <div className="flex flex-wrap gap-3 mt-6 pt-6 border-t">
              <Button
                variant={task.status === "completed" ? "secondary" : "primary"}
                onClick={handleToggleComplete}
              >
                {task.status === "completed"
                  ? "Mark as Incomplete"
                  : "Mark as Complete"}
              </Button>

              <Button variant="secondary" onClick={() => setIsEditing(true)}>
                Edit Task
              </Button>

              <Button
                variant="danger"
                onClick={() => setShowDeleteModal(true)}
                disabled={isDeleting}
              >
                Delete Task
              </Button>
            </div>
          </Card>
        )}

        {/* Delete Confirmation Modal */}
        <Modal
          isOpen={showDeleteModal}
          onClose={() => setShowDeleteModal(false)}
          onConfirm={handleDeleteTask}
          title="Delete Task"
          description="Are you sure you want to delete this task? This action cannot be undone."
          confirmLabel="Delete"
          cancelLabel="Cancel"
          confirmVariant="danger"
          isLoading={isDeleting}
        />
      </div>
    </div>
  );
}
