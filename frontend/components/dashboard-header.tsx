"use client"

import { Button } from "@/components/ui/button"
import { ListTodo, LogOut } from "lucide-react"
import Link from "next/link"
import { useRouter } from "next/navigation"

interface DashboardHeaderProps {
  userEmail: string
}

export function DashboardHeader({ userEmail }: DashboardHeaderProps) {
  const router = useRouter()

  const handleSignOut = () => {
    // ⭐ CRITICAL FIX: Use JWT auth (localStorage) instead of Supabase ⭐
    localStorage.removeItem('token')
    router.push("/auth/login")
  }

  return (
    <header className="border-b border-border bg-card">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
        <Link href="/dashboard" className="flex items-center gap-2">
          <ListTodo className="h-6 w-6 text-emerald-600" />
          <span className="text-xl font-semibold">TodoApp</span>
        </Link>
        <div className="flex items-center gap-4">
          <span className="text-sm text-muted-foreground">{userEmail}</span>
          <Button variant="ghost" size="sm" onClick={handleSignOut}>
            <LogOut className="mr-2 h-4 w-4" />
            Sign out
          </Button>
        </div>
      </div>
    </header>
  )
}
