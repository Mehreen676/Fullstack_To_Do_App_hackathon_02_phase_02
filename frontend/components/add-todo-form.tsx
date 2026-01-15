"use client"

import type React from "react"
import { api } from "@/lib/api"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Textarea } from "@/components/ui/textarea"
import { Plus, ChevronDown, ChevronUp } from "lucide-react"
import { useState } from "react"
import type { Todo } from "@/lib/types"

interface AddTodoFormProps {
  onTaskAdded?: (newTask: Todo) => Promise<void>
}

export function AddTodoForm({ onTaskAdded }: AddTodoFormProps) {
  const [title, setTitle] = useState("")
  const [description, setDescription] = useState("")
  const [isExpanded, setIsExpanded] = useState(false)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!title.trim()) {
      setError("Title is required")
      return
    }

    setIsLoading(true)
    setError(null)

    try {
      // ⭐ CRITICAL: API call returns the created task ⭐
      const newTask = await api.post<Todo>("/api/tasks", {
        title: title.trim(),
        description: description.trim() || null,
        status: "incomplete"
      })

      console.log("✅ Task created:", newTask)

      // ⭐ CRITICAL: Optimistic update - pass new task to parent ⭐
      if (onTaskAdded) {
        await onTaskAdded(newTask)
      }

      // Reset form AFTER optimistic update
      setTitle("")
      setDescription("")
      setIsExpanded(false)

    } catch (error) {
      console.error("Error adding task:", error)
      setError(error instanceof Error ? error.message : "Failed to add task")
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mb-8">
      <div className="p-4 border rounded-xl border-border bg-card">
        <div className="flex gap-3">
          <Input
            placeholder="What needs to be done?"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="flex-1"
            disabled={isLoading}
          />
          <Button
            type="submit"
            disabled={isLoading || !title.trim()}
            className="bg-emerald-600 hover:bg-emerald-700"
          >
            <Plus className="w-4 h-4 mr-2" />
            {isLoading ? "Adding..." : "Add Task"}
          </Button>
        </div>

        {error && (
          <p className="mt-3 text-sm text-destructive">{error}</p>
        )}

        <Button
          type="button"
          variant="ghost"
          size="sm"
          className="mt-3"
          onClick={() => setIsExpanded(!isExpanded)}
        >
          {isExpanded ? (
            <>
              <ChevronUp className="w-4 h-4" />
              Hide description
            </>
          ) : (
            <>
              <ChevronDown className="w-4 h-4" />
              Add description
            </>
          )}
        </Button>

        {isExpanded && (
          <Textarea
            placeholder="Add more details about this task..."
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="mt-3"
            rows={3}
            disabled={isLoading}
          />
        )}
      </div>
    </form>
  )
}
