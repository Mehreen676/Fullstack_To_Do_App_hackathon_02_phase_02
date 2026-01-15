"use client"

import { useEffect, useState, useCallback } from "react"
import { useRouter } from "next/navigation"
import { DashboardHeader } from "@/components/dashboard-header"
import { TodoList } from "@/components/todo-list"
import { AddTodoForm } from "@/components/add-todo-form"
import type { Todo, TodoApiResponse } from "@/lib/types"

export default function DashboardPage() {
  const router = useRouter()
  const [todos, setTodos] = useState<Todo[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [userEmail, setUserEmail] = useState("user@example.com")

  const fetchTodos = useCallback(async () => {
    const token = localStorage.getItem('token')

    if (!token) {
      router.push("/auth/login")
      return
    }

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/tasks`, {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
        cache: 'no-store',
      })

      if (!response.ok) {
        if (response.status === 401) {
          localStorage.removeItem('token')
          router.push("/auth/login")
          return
        }
        throw new Error(`Failed to fetch tasks: ${response.status}`)
      }

      const result: TodoApiResponse = await response.json()
      console.log("✅ Fetched todos:", result.tasks?.length || 0, "tasks")
      setTodos(result.tasks || [])
    } catch (error) {
      console.error("Error fetching tasks:", error)
      setTodos([])
    } finally {
      setIsLoading(false)
    }
  }, [router])

  // ⭐ CRITICAL: Optimistic task addition - update UI immediately ⭐
  const handleTaskAdded = useCallback(async (newTask: Todo) => {
    // Optimistically add task to UI
    setTodos(prev => [newTask, ...prev])

    // Refetch in background to ensure consistency
    await fetchTodos()
  }, [fetchTodos])

  // ⭐ CRITICAL: Optimistic task update - update UI immediately ⭐
  const handleTaskUpdated = useCallback(async (taskId: string, updates: Partial<Todo>) => {
    // Optimistically update task in UI
    setTodos(prev => prev.map(task =>
      task.id === taskId ? { ...task, ...updates } : task
    ))

    // Refetch in background to ensure consistency
    await fetchTodos()
  }, [fetchTodos])

  // ⭐ CRITICAL: Optimistic task deletion - update UI immediately ⭐
  const handleTaskDeleted = useCallback(async (taskId: string) => {
    // Optimistically remove task from UI
    setTodos(prev => prev.filter(task => task.id !== taskId))

    // Refetch in background to ensure consistency
    await fetchTodos()
  }, [fetchTodos])

  useEffect(() => {
    fetchTodos()
  }, [fetchTodos])

  if (isLoading) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center">
        <div className="text-muted-foreground">Loading...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-background">
      <DashboardHeader userEmail={userEmail} />
      <main className="mx-auto max-w-3xl px-6 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-foreground">My Tasks</h1>
          <p className="mt-1 text-muted-foreground">Manage your tasks and stay productive</p>
        </div>
        <AddTodoForm onTaskAdded={handleTaskAdded} />
        <TodoList
          todos={todos}
          onTaskUpdated={handleTaskUpdated}
          onTaskDeleted={handleTaskDeleted}
        />
      </main>
    </div>
  )
}
