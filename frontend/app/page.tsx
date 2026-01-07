/**
 * Landing page / Home page.
 *
 * Redirects to login or tasks based on authentication status.
 */

"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

export default function Home() {
  const router = useRouter();

  useEffect(() => {
    // Check authentication status from localStorage
    const token = localStorage.getItem("token");

    if (token) {
      // Redirect authenticated users to task dashboard
      router.push("/tasks");
    } else {
      // Redirect unauthenticated users to login
      router.push("/login");
    }
  }, [router]);

  // Show loading state while redirecting
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
    </main>
  );
}
