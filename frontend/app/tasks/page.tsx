/**
 * Tasks List page - View all tasks for the authenticated user.
 *
 * Per US2: User can view all their tasks in a list.
 * Per FR-019, FR-020: Supports filtering by status and priority.
 */

"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import TaskList from "@/components/tasks/TaskList";
import Button from "@/components/ui/Button";
import { TaskListSkeleton } from "@/components/ui/Skeleton";
import { Task, TaskStatus, TaskPriority } from "@/lib/types";
import { api } from "@/lib/api";

export default function TasksPage() {
  const router = useRouter();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Filter states
  const [statusFilter, setStatusFilter] = useState<TaskStatus | "all">("all");
  const [priorityFilter, setPriorityFilter] = useState<TaskPriority | "all">(
    "all"
  );

  /**
   * Fetch tasks from API.
   *
   * Per FR-018: Only fetches tasks belonging to authenticated user.
   */
  const fetchTasks = async () => {
    setIsLoading(true);
    setError(null);

    try {
      // Build query params
      const params = new URLSearchParams();

      if (statusFilter !== "all") {
        params.append("status", statusFilter);
      }

      if (priorityFilter !== "all") {
        params.append("priority", priorityFilter);
      }

      const queryString = params.toString();
      const endpoint = `/tasks${queryString ? `?${queryString}` : ""}`;

      const response = await api.get<{
        tasks: Task[];
        total: number;
      }>(endpoint);

      setTasks(response.tasks);
    } catch (err: any) {
      setError(err.message || "Failed to load tasks");
    } finally {
      setIsLoading(false);
    }
  };

  /**
   * Load tasks on mount and when filters change.
   */
  useEffect(() => {
    fetchTasks();
  }, [statusFilter, priorityFilter]);

  /**
   * Handle task click - navigate to task detail.
   */
  const handleTaskClick = (task: Task) => {
    router.push(`/tasks/${task.id}`);
  };

  /**
   * Handle create new task button click.
   */
  const handleCreateTask = () => {
    router.push("/tasks/new");
  };

  return (
    <div className="container mx-auto px-4 py-8">
      {/* Header */}
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">My Tasks</h1>
          <p className="text-sm text-gray-600 mt-1">
            {tasks.length} {tasks.length === 1 ? "task" : "tasks"}
          </p>
        </div>

        <Button variant="primary" onClick={handleCreateTask}>
          + New Task
        </Button>
      </div>

      {/* Filters */}
      <div className="flex flex-wrap gap-4 mb-6">
        {/* Status Filter */}
        <div>
          <label
            htmlFor="status-filter"
            className="block text-sm font-medium text-gray-700 mb-1"
          >
            Status
          </label>
          <select
            id="status-filter"
            value={statusFilter}
            onChange={(e) =>
              setStatusFilter(e.target.value as TaskStatus | "all")
            }
            className="input-field"
          >
            <option value="all">All Statuses</option>
            <option value="incomplete">Incomplete</option>
            <option value="completed">Completed</option>
          </select>
        </div>

        {/* Priority Filter */}
        <div>
          <label
            htmlFor="priority-filter"
            className="block text-sm font-medium text-gray-700 mb-1"
          >
            Priority
          </label>
          <select
            id="priority-filter"
            value={priorityFilter}
            onChange={(e) =>
              setPriorityFilter(e.target.value as TaskPriority | "all")
            }
            className="input-field"
          >
            <option value="all">All Priorities</option>
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
        </div>

        {/* Clear Filters */}
        {(statusFilter !== "all" || priorityFilter !== "all") && (
          <div className="flex items-end">
            <Button
              variant="secondary"
              size="sm"
              onClick={() => {
                setStatusFilter("all");
                setPriorityFilter("all");
              }}
            >
              Clear Filters
            </Button>
          </div>
        )}
      </div>

      {/* Loading State */}
      {isLoading && (
        <div className="flex justify-center items-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
        </div>
      )}

      {/* Error State */}
      {error && !isLoading && (
        <div className="p-4 bg-red-50 border border-red-200 rounded-md mb-6">
          <p className="text-sm text-red-600">{error}</p>
          <Button
            variant="secondary"
            size="sm"
            onClick={fetchTasks}
            className="mt-2"
          >
            Try Again
          </Button>
        </div>
      )}

      {/* Task List */}
      {!isLoading && !error && (
        <TaskList tasks={tasks} onTaskClick={handleTaskClick} />
      )}
    </div>
  );
}
