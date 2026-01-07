/**
 * TaskCard component - Display a single task in a card.
 *
 * Shows task details with visual indicators for priority and status.
 */

"use client";

import { Task } from "@/lib/types";
import Card from "@/components/ui/Card";

export interface TaskCardProps {
  task: Task;
  onClick?: () => void;
}

export default function TaskCard({ task, onClick }: TaskCardProps) {
  /**
   * Get priority badge styling.
   */
  const getPriorityStyles = () => {
    switch (task.priority) {
      case "high":
        return "bg-red-100 text-red-800 border-red-200";
      case "medium":
        return "bg-yellow-100 text-yellow-800 border-yellow-200";
      case "low":
        return "bg-green-100 text-green-800 border-green-200";
      default:
        return "bg-gray-100 text-gray-800 border-gray-200";
    }
  };

  /**
   * Get status badge styling.
   */
  const getStatusStyles = () => {
    switch (task.status) {
      case "completed":
        return "bg-green-100 text-green-800 border-green-200";
      case "incomplete":
        return "bg-blue-100 text-blue-800 border-blue-200";
      default:
        return "bg-gray-100 text-gray-800 border-gray-200";
    }
  };

  /**
   * Format date for display.
   */
  const formatDate = (dateString: string | null) => {
    if (!dateString) return null;

    const date = new Date(dateString);
    const now = new Date();
    const isOverdue = date < now && task.status === "incomplete";

    const formatted = date.toLocaleDateString("en-US", {
      month: "short",
      day: "numeric",
      year: date.getFullYear() !== now.getFullYear() ? "numeric" : undefined
    });

    return (
      <span className={isOverdue ? "text-red-600 font-medium" : "text-gray-600"}>
        {isOverdue ? "Overdue: " : "Due: "}
        {formatted}
      </span>
    );
  };

  return (
    <Card
      variant="default"
      className={`cursor-pointer hover:shadow-md transition-shadow ${
        task.status === "completed" ? "opacity-75" : ""
      }`}
      onClick={onClick}
    >
      {/* Header with Title and Status */}
      <div className="flex items-start justify-between gap-4 mb-2">
        <h3
          className={`text-lg font-semibold ${
            task.status === "completed"
              ? "line-through text-gray-500"
              : "text-gray-900"
          }`}
        >
          {task.title}
        </h3>

        <span
          className={`px-2 py-1 text-xs font-medium rounded-full border ${getStatusStyles()}`}
        >
          {task.status}
        </span>
      </div>

      {/* Description */}
      {task.description && (
        <p className="text-sm text-gray-600 mb-3 line-clamp-2">
          {task.description}
        </p>
      )}

      {/* Metadata Row */}
      <div className="flex items-center gap-3 text-sm">
        {/* Priority Badge */}
        {task.priority && (
          <span
            className={`px-2 py-1 text-xs font-medium rounded border ${getPriorityStyles()}`}
          >
            {task.priority}
          </span>
        )}

        {/* Due Date */}
        {task.due_date && (
          <span className="text-xs">{formatDate(task.due_date)}</span>
        )}

        {/* Created Date (if no due date) */}
        {!task.due_date && (
          <span className="text-xs text-gray-500">
            Created {new Date(task.created_at).toLocaleDateString()}
          </span>
        )}
      </div>
    </Card>
  );
}
