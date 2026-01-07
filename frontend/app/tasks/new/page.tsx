/**
 * New Task page - Create a new todo task.
 *
 * Per US1: User can create new todo tasks with title and optional description.
 */

"use client";

import { useRouter } from "next/navigation";
import Card from "@/components/ui/Card";
import TaskForm from "@/components/tasks/TaskForm";
import { api } from "@/lib/api";
import { TaskCreateInput } from "@/lib/types";

export default function NewTaskPage() {
  const router = useRouter();

  /**
   * Handle task creation.
   *
   * Per FR-011: Task will be associated with authenticated user via JWT.
   * Per FR-016: System will set created_at timestamp.
   */
  const handleCreateTask = async (data: TaskCreateInput) => {
    try {
      await api.post("/tasks", data);

      // Redirect to task list on success
      router.push("/tasks");
    } catch (error: any) {
      // TaskForm will display the error
      throw error;
    }
  };

  /**
   * Handle cancel - go back to task list.
   */
  const handleCancel = () => {
    router.push("/tasks");
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">
          Create New Task
        </h1>

        <Card variant="default">
          <TaskForm
            onSubmit={handleCreateTask}
            onCancel={handleCancel}
            submitLabel="Create Task"
          />
        </Card>
      </div>
    </div>
  );
}
