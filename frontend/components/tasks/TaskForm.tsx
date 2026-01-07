/**
 * TaskForm component for creating and editing tasks.
 *
 * Client component with form validation and API integration.
 */

"use client";

import { useState, FormEvent } from "react";
import Button from "@/components/ui/Button";
import Input from "@/components/ui/Input";
import { TaskPriority, TaskCreateInput, Task } from "@/lib/types";

export interface TaskFormProps {
  initialData?: Task;
  onSubmit: (data: TaskCreateInput) => Promise<void>;
  onCancel?: () => void;
  submitLabel?: string;
}

export default function TaskForm({
  initialData,
  onSubmit,
  onCancel,
  submitLabel = "Create Task"
}: TaskFormProps) {
  const [formData, setFormData] = useState<TaskCreateInput>({
    title: initialData?.title || "",
    description: initialData?.description || "",
    priority: initialData?.priority || undefined,
    due_date: initialData?.due_date || undefined
  });

  const [errors, setErrors] = useState<Record<string, string>>({});
  const [isSubmitting, setIsSubmitting] = useState(false);

  /**
   * Validate form data.
   *
   * Per FR-012: Title is required.
   */
  const validate = (): boolean => {
    const newErrors: Record<string, string> = {};

    if (!formData.title || formData.title.trim().length === 0) {
      newErrors.title = "Title is required";
    } else if (formData.title.length > 500) {
      newErrors.title = "Title must be less than 500 characters";
    }

    if (formData.description && formData.description.length > 2000) {
      newErrors.description = "Description must be less than 2000 characters";
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  /**
   * Handle form submission.
   */
  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    if (!validate()) {
      return;
    }

    setIsSubmitting(true);
    setErrors({});

    try {
      await onSubmit(formData);
    } catch (error: any) {
      setErrors({
        submit: error.message || "Failed to save task. Please try again."
      });
    } finally {
      setIsSubmitting(false);
    }
  };

  /**
   * Handle input changes.
   */
  const handleChange = (
    field: keyof TaskCreateInput,
    value: string | TaskPriority | undefined
  ) => {
    setFormData((prev) => ({
      ...prev,
      [field]: value
    }));

    // Clear error for this field
    if (errors[field]) {
      setErrors((prev) => {
        const newErrors = { ...prev };
        delete newErrors[field];
        return newErrors;
      });
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {/* Title Field */}
      <Input
        id="title"
        label="Title"
        type="text"
        value={formData.title}
        onChange={(e) => handleChange("title", e.target.value)}
        error={errors.title}
        placeholder="Enter task title"
        required
        disabled={isSubmitting}
        maxLength={500}
      />

      {/* Description Field */}
      <div className="w-full">
        <label
          htmlFor="description"
          className="block text-sm font-medium text-gray-700 mb-1"
        >
          Description
        </label>
        <textarea
          id="description"
          value={formData.description || ""}
          onChange={(e) => handleChange("description", e.target.value)}
          placeholder="Enter task description (optional)"
          className={`input-field w-full min-h-[100px] ${
            errors.description ? "border-red-500 focus:ring-red-500" : ""
          }`}
          disabled={isSubmitting}
        />
        {errors.description && (
          <p className="mt-1 text-sm text-red-600">{errors.description}</p>
        )}
      </div>

      {/* Priority Field */}
      <div className="w-full">
        <label
          htmlFor="priority"
          className="block text-sm font-medium text-gray-700 mb-1"
        >
          Priority (Optional)
        </label>
        <select
          id="priority"
          value={formData.priority || ""}
          onChange={(e) =>
            handleChange(
              "priority",
              e.target.value ? (e.target.value as TaskPriority) : undefined
            )
          }
          className="input-field w-full"
          disabled={isSubmitting}
        >
          <option value="">No priority</option>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>

      {/* Due Date Field */}
      <Input
        id="due_date"
        label="Due Date (Optional)"
        type="datetime-local"
        value={
          formData.due_date
            ? new Date(formData.due_date).toISOString().slice(0, 16)
            : ""
        }
        onChange={(e) =>
          handleChange(
            "due_date",
            e.target.value ? new Date(e.target.value).toISOString() : undefined
          )
        }
        disabled={isSubmitting}
      />

      {/* Submit Error */}
      {errors.submit && (
        <div className="p-3 bg-red-50 border border-red-200 rounded-md">
          <p className="text-sm text-red-600">{errors.submit}</p>
        </div>
      )}

      {/* Form Actions */}
      <div className="flex gap-4 justify-end">
        {onCancel && (
          <Button
            type="button"
            variant="secondary"
            onClick={onCancel}
            disabled={isSubmitting}
          >
            Cancel
          </Button>
        )}
        <Button
          type="submit"
          variant="primary"
          isLoading={isSubmitting}
          disabled={isSubmitting}
        >
          {submitLabel}
        </Button>
      </div>
    </form>
  );
}
