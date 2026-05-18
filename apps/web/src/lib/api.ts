/**
 * Type-safe API client for the governance backend.
 * All requests go through Next.js rewrites to avoid CORS.
 */

const API_BASE = "/api/v1";

interface RequestOptions {
  method?: string;
  body?: unknown;
  headers?: Record<string, string>;
  token?: string;
}

class ApiError extends Error {
  constructor(
    public status: number,
    public detail: string,
  ) {
    super(detail);
    this.name = "ApiError";
  }
}

async function request<T>(
  path: string,
  options: RequestOptions = {},
): Promise<T> {
  const { method = "GET", body, headers = {}, token } = options;

  const config: RequestInit = {
    method,
    headers: {
      "Content-Type": "application/json",
      ...headers,
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
  };

  if (body && method !== "GET") {
    config.body = JSON.stringify(body);
  }

  const response = await fetch(`${API_BASE}${path}`, config);

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Unknown error" }));
    throw new ApiError(response.status, error.detail || "Request failed");
  }

  return response.json() as Promise<T>;
}

export const api = {
  // Health
  health: () => request<{ status: string; version: string }>("/health"),

  // Auth
  auth: {
    login: (email: string, password: string) =>
      request<{ access_token: string; refresh_token: string }>("/auth/login", {
        method: "POST",
        body: { email, password },
      }),
    register: (data: { email: string; username: string; password: string }) =>
      request("/auth/register", { method: "POST", body: data }),
    me: (token: string) =>
      request("/auth/me", { token }),
  },

  // Projects
  projects: {
    list: (params?: Record<string, string>) => {
      const query = params ? `?${new URLSearchParams(params)}` : "";
      return request<unknown[]>(`/projects${query}`);
    },
    get: (id: string) => request(`/projects/${id}`),
    stats: () => request("/projects/stats"),
  },

  // Documents
  documents: {
    list: (params?: Record<string, string>) => {
      const query = params ? `?${new URLSearchParams(params)}` : "";
      return request<unknown[]>(`/documents${query}`);
    },
    get: (id: string) => request(`/documents/${id}`),
    chunks: (id: string) => request(`/documents/${id}/chunks`),
  },

  // Sources
  sources: {
    list: (params?: Record<string, string>) => {
      const query = params ? `?${new URLSearchParams(params)}` : "";
      return request<unknown[]>(`/sources${query}`);
    },
    get: (id: string) => request(`/sources/${id}`),
  },

  // Query
  query: {
    ask: (query: string, filters?: Record<string, string>, token?: string) =>
      request("/query", {
        method: "POST",
        body: { query, filters },
        token,
      }),
    search: (query: string, params?: Record<string, string>) => {
      const searchParams = new URLSearchParams({ query, ...params });
      return request(`/query/search?${searchParams}`, { method: "POST" });
    },
  },
};

export { ApiError };
