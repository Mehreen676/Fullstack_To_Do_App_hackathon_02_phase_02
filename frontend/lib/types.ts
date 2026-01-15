export interface Todo {
  id: string
  user_id: string
  title: string
  description: string | null
  status: 'incomplete' | 'completed'
  priority?: 'low' | 'medium' | 'high' | null
  due_date?: string | null
  created_at: string
  updated_at: string
}

// ⭐ CRITICAL FIX: Match backend response structure exactly ⭐
// Backend returns: { tasks: [...], total: number, skip: number, limit: number, has_more: boolean }
export interface TodoApiResponse {
  tasks: Todo[];  // ✅ Changed from 'data' to 'tasks' to match backend
  total: number;
  skip: number;
  limit: number;
  has_more: boolean;
}

// For creating/updating tasks
export interface CreateTodoRequest {
  title: string;
  description?: string | null;
  priority?: 'low' | 'medium' | 'high';
  due_date?: string;
}

export interface UpdateTodoRequest {
  title?: string;
  description?: string | null;
  status?: 'incomplete' | 'completed';
  priority?: 'low' | 'medium' | 'high' | null;
  due_date?: string | null;
}
