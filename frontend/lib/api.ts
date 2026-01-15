/**
 * Centralized API client with automatic JWT token attachment.
 *
 * All API calls should go through this module to ensure:
 * 1. JWT tokens are automatically attached to requests
 * 2. Consistent error handling across the application
 * 3. Base URL configuration from environment variables
 */

// Get JWT token from localStorage
function getToken(): string | null {
  if (typeof window === "undefined") {
    return null;
  }
  return localStorage.getItem("token");
}

// API base URL from environment
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

/**
 * API error class for structured error handling.
 */
export class ApiError extends Error {
  constructor(
    message: string,
    public statusCode: number,
    public details?: any
  ) {
    super(message);
    this.name = "ApiError";
  }
}

/**
 * Make authenticated API request.
 *
 * Automatically attaches JWT token from Better Auth to Authorization header.
 *
 * @param endpoint - API endpoint path (e.g., "/api/tasks")
 * @param options - Fetch options
 * @returns Response data
 * @throws ApiError on HTTP errors
 */
export async function apiRequest<T = any>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  try {
    // Get JWT token from localStorage
    const token = getToken();

    // Build headers with JWT token
    const headers: HeadersInit = {
      "Content-Type": "application/json",
      ...options.headers,
    };

    // Attach Authorization header if token exists
    if (token) {
      headers["Authorization"] = `Bearer ${token}`;
    }

    // Make request
    // ⭐ CRITICAL FIX: Increased timeout from 5s to 15s to handle slow database operations ⭐
    // Backend PATCH /status endpoint can take 2-3 seconds due to DB queries
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers,
      signal: AbortSignal.timeout(15000), // 15 seconds timeout
    });

    // Handle 401 Unauthorized - redirect to login
    if (response.status === 401) {
      // Token invalid or expired
      if (typeof window !== "undefined") {
        window.location.href = "/login";
      }
      throw new ApiError("Unauthorized - please log in", 401);
    }

    // Handle 403 Forbidden
    if (response.status === 403) {
      throw new ApiError("Forbidden - you don't have access to this resource", 403);
    }

    // Handle other HTTP errors
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new ApiError(
        errorData.detail || `HTTP ${response.status}: ${response.statusText}`,
        response.status,
        errorData
      );
    }

    // Handle 204 No Content (e.g., DELETE operations)
    if (response.status === 204) {
      return null as T;
    }

    // Parse and return JSON response
    const data = await response.json();
    return data as T;

  } catch (error) {
    // Re-throw ApiError as-is
    if (error instanceof ApiError) {
      throw error;
    }

    // Handle network/timeout errors
    if (error instanceof Error) {
      throw new ApiError(
        `Network error: ${error.message}`,
        0,
        { originalError: error }
      );
    }

    // Unknown error
    throw new ApiError("Unknown error occurred", 0);
  }
}

/**
 * Convenience methods for common HTTP verbs.
 */
export const api = {
  /**
   * GET request
   */
  get: <T = any>(endpoint: string, options?: RequestInit) =>
    apiRequest<T>(endpoint, { ...options, method: "GET" }),

  /**
   * POST request
   */
  post: <T = any>(endpoint: string, data?: any, options?: RequestInit) =>
    apiRequest<T>(endpoint, {
      ...options,
      method: "POST",
      body: data ? JSON.stringify(data) : undefined,
    }),

  /**
   * PUT request
   */
  put: <T = any>(endpoint: string, data?: any, options?: RequestInit) =>
    apiRequest<T>(endpoint, {
      ...options,
      method: "PUT",
      body: data ? JSON.stringify(data) : undefined,
    }),

  /**
   * PATCH request
   */
  patch: <T = any>(endpoint: string, data?: any, options?: RequestInit) =>
    apiRequest<T>(endpoint, {
      ...options,
      method: "PATCH",
      body: data ? JSON.stringify(data) : undefined,
    }),

  /**
   * DELETE request
   */
  delete: <T = any>(endpoint: string, options?: RequestInit) =>
    apiRequest<T>(endpoint, { ...options, method: "DELETE" }),
};
