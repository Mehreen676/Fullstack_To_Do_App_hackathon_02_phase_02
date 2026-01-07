/**
 * Header component with navigation and user info.
 */

import { getCurrentUser } from "@/lib/auth";
import Navigation from "./Navigation";

export default async function Header() {
  const user = await getCurrentUser();

  return (
    <header className="bg-white border-b border-gray-200">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <div className="flex items-center gap-2">
            <h1 className="text-2xl font-bold text-primary-600">
              <a href="/">Todo App</a>
            </h1>
          </div>

          {/* Navigation */}
          <Navigation />

          {/* User info */}
          {user && (
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-600">
                {user.email}
              </span>
              <button className="btn-secondary text-sm">
                Log Out
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  );
}
