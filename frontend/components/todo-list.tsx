"use client"

import { useState } from "react"
import { TodoItem } from "@/components/todo-item"
import type { Todo } from "@/lib/types"
import { CheckCircle2, Circle, ListTodo } from "lucide-react"

interface TodoListProps {
  todos: Todo[]
  onTaskUpdated?: (taskId: string, updates: Partial<Todo>) => Promise<void>
  onTaskDeleted?: (taskId: string) => Promise<void>
}

export function TodoList({ todos, onTaskUpdated, onTaskDeleted }: TodoListProps) {
  const [filter, setFilter] = useState<"all" | "active" | "completed">("all")

  // ⭐ CRITICAL: Filter directly from props - no local state duplication ⭐
  const filteredTodos = todos.filter((todo) => {
    if (filter === "active") return todo.status === 'incomplete'
    if (filter === "completed") return todo.status === 'completed'
    return true
  })

  const activeTodos = todos.filter((todo) => todo.status === 'incomplete').length
  const completedTodos = todos.filter((todo) => todo.status === 'completed').length

  return (
    <div>
      {/* Filter tabs */}
      <div className="mb-6 flex gap-2">
        <button
          onClick={() => setFilter("all")}
          className={`flex items-center gap-2 rounded-lg px-4 py-2 text-sm font-medium transition-colors ${
            filter === "all" ? "bg-emerald-100 text-emerald-700" : "text-muted-foreground hover:bg-muted"
          }`}
        >
          <ListTodo className="h-4 w-4" />
          All ({todos.length})
        </button>
        <button
          onClick={() => setFilter("active")}
          className={`flex items-center gap-2 rounded-lg px-4 py-2 text-sm font-medium transition-colors ${
            filter === "active" ? "bg-emerald-100 text-emerald-700" : "text-muted-foreground hover:bg-muted"
          }`}
        >
          <Circle className="h-4 w-4" />
          Active ({activeTodos})
        </button>
        <button
          onClick={() => setFilter("completed")}
          className={`flex items-center gap-2 rounded-lg px-4 py-2 text-sm font-medium transition-colors ${
            filter === "completed" ? "bg-emerald-100 text-emerald-700" : "text-muted-foreground hover:bg-muted"
          }`}
        >
          <CheckCircle2 className="h-4 w-4" />
          Completed ({completedTodos})
        </button>
      </div>

      {/* Todo items */}
      <div className="space-y-3">
        {filteredTodos.length === 0 ? (
          <div className="rounded-xl border border-dashed border-border py-12 text-center">
            <ListTodo className="mx-auto h-12 w-12 text-muted-foreground/50" />
            <p className="mt-4 text-muted-foreground">
              {filter === "all"
                ? "No tasks yet. Add one above!"
                : filter === "active"
                  ? "No active tasks"
                  : "No completed tasks"}
            </p>
          </div>
        ) : (
          filteredTodos.map((todo) => (
            <TodoItem
              key={todo.id}
              todo={todo}
              onTaskUpdated={onTaskUpdated}
              onTaskDeleted={onTaskDeleted}
            />
          ))
        )}
      </div>
    </div>
  )
}
