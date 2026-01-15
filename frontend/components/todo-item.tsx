"use client"

import { api } from "@/lib/api"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Textarea } from "@/components/ui/textarea"
import { Check, Pencil, Trash2, X } from "lucide-react"
import { useState } from "react"
import type { Todo } from "@/lib/types"

interface TodoItemProps {
  todo: Todo
  onTaskUpdated?: (taskId: string, updates: Partial<Todo>) => Promise<void>
  onTaskDeleted?: (taskId: string) => Promise<void>
}

export function TodoItem({ todo, onTaskUpdated, onTaskDeleted }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false)
  const [title, setTitle] = useState(todo.title)
  const [description, setDescription] = useState(todo.description || "")
  const [isLoading, setIsLoading] = useState(false)

  const handleToggleComplete = async () => {
    setIsLoading(true)

    try {
      // ⭐ CRITICAL: Optimistic update - toggle status immediately in UI ⭐
      const newStatus = todo.status === 'completed' ? 'incomplete' : 'completed'

      if (onTaskUpdated) {
        await onTaskUpdated(todo.id, { status: newStatus })
      }

      // API call happens in background via the callback's refetch
      await api.patch(`/api/tasks/${todo.id}/status`, {})

    } catch (error) {
      console.error("Error toggling task status:", error)
      const errorMsg = error instanceof Error ? error.message : "Failed to update task"
      alert(`Failed to update task: ${errorMsg}`)

      // ⭐ Revert optimistic update on error ⭐
      if (onTaskUpdated) {
        await onTaskUpdated(todo.id, { status: todo.status })
      }
    } finally {
      setIsLoading(false)
    }
  }

  const handleUpdate = async () => {
    if (!title.trim()) return

    setIsLoading(true)

    try {
      await api.put(`/api/tasks/${todo.id}`, {
        title: title.trim(),
        description: description.trim() || null,
        status: todo.status
      })

      // ⭐ CRITICAL: Optimistic update ⭐
      if (onTaskUpdated) {
        await onTaskUpdated(todo.id, {
          title: title.trim(),
          description: description.trim() || null
        })
      }

      setIsEditing(false)
    } catch (error) {
      console.error("Error updating task:", error)
      alert("Failed to update task. Please try again.")
    } finally {
      setIsLoading(false)
    }
  }

  const handleDelete = async () => {
    if (!confirm('Are you sure you want to delete this task?')) return

    setIsLoading(true)

    try {
      // ⭐ CRITICAL: Optimistic deletion ⭐
      if (onTaskDeleted) {
        await onTaskDeleted(todo.id)
      }

      // API call happens in background via the callback's refetch
      await api.delete(`/api/tasks/${todo.id}`)

    } catch (error) {
      console.error("Error deleting task:", error)
      alert("Failed to delete task. Please try again.")
    } finally {
      setIsLoading(false)
    }
  }

  const handleCancelEdit = () => {
    setTitle(todo.title)
    setDescription(todo.description || "")
    setIsEditing(false)
  }

  if (isEditing) {
    return (
      <div className="rounded-xl border border-border bg-card p-4">
        <Input value={title} onChange={(e) => setTitle(e.target.value)} className="mb-3" placeholder="Task title" />
        <Textarea
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          className="mb-3"
          placeholder="Description (optional)"
          rows={2}
        />
        <div className="flex justify-end gap-2">
          <Button variant="ghost" size="sm" onClick={handleCancelEdit} disabled={isLoading}>
            <X className="mr-1 h-4 w-4" />
            Cancel
          </Button>
          <Button
            size="sm"
            onClick={handleUpdate}
            disabled={isLoading || !title.trim()}
            className="bg-emerald-600 hover:bg-emerald-700"
          >
            <Check className="mr-1 h-4 w-4" />
            Save
          </Button>
        </div>
      </div>
    )
  }

  return (
    <div
      className={`group rounded-xl border border-border bg-card p-4 transition-colors ${
        todo.status === 'completed' ? "bg-muted/50" : ""
      }`}
    >
      <div className="flex flex-col gap-2">
        {/* Test button for toggle */}
        <button
          onClick={handleToggleComplete}
          className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 font-bold"
          disabled={isLoading}
        >
          {isLoading ? 'Loading...' : `Toggle Status (${todo.status})`}
        </button>

        <div className="flex items-start gap-3">
          <div className="flex-1 min-w-0">
            <p className={`font-medium ${todo.status === 'completed' ? "text-muted-foreground line-through" : "text-foreground"}`}>
              {todo.title}
            </p>
            {todo.description && (
              <p
                className={`mt-1 text-sm ${
                  todo.status === 'completed' ? "text-muted-foreground/70 line-through" : "text-muted-foreground"
                }`}
              >
                {todo.description}
              </p>
            )}
          </div>
          <div className="flex gap-1">
            <Button
              variant="ghost"
              size="icon"
              className="h-8 w-8"
              onClick={() => setIsEditing(true)}
              disabled={isLoading}
            >
              <Pencil className="h-4 w-4" />
              <span className="sr-only">Edit</span>
            </Button>
            <Button
              variant="ghost"
              size="icon"
              className="h-8 w-8 text-destructive hover:text-destructive"
              onClick={handleDelete}
              disabled={isLoading}
            >
              <Trash2 className="h-4 w-4" />
              <span className="sr-only">Delete</span>
            </Button>
          </div>
        </div>
      </div>
    </div>
  )
}
