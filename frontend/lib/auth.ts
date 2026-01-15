/**
 * Better Auth configuration for JWT-based authentication.
 *
 * This module configures Better Auth to work with our FastAPI backend
 * using JWT tokens with a shared secret.
 */

import { betterAuth } from "better-auth";

// Better Auth client configuration
export const authClient = betterAuth({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",

  // JWT configuration matching backend settings
  session: {
    cookieName: "todo_app_session",
    expiresIn: 60 * 60 * 24, // 24 hours (matches backend JWT_EXPIRATION_MINUTES)
  },

  // Email/password authentication
  emailAndPassword: {
    enabled: true,
    requireEmailVerification: false, // Disable for Phase II
  },

  // Secret shared with backend (must match backend JWT_SECRET)
  secret: process.env.AUTH_SECRET || "your-secret-key-here",
});

/**
 * Get current JWT token from Better Auth session.
 *
 * @returns JWT token string or null if not authenticated
 */
export async function getToken(): Promise<string | null> {
  try {
    const session = await authClient.getSession();
    return session?.token || null;
  } catch (error) {
    console.error("Failed to get token:", error);
    return null;
  }
}

/**
 * Check if user is authenticated.
 *
 * @returns true if user has valid session
 */
export async function isAuthenticated(): Promise<boolean> {
  const token = await getToken();
  return token !== null;
}

/**
 * Get current user data from session.
 *
 * @returns User data or null if not authenticated
 */
export async function getCurrentUser() {
  try {
    const session = await authClient.getSession();
    return session?.user || null;
  } catch (error) {
    console.error("Failed to get user:", error);
    return null;
  }
}

// Export types for use in components
export type { Session, User } from "better-auth";
