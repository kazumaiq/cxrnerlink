const API_BASE = import.meta.env.VITE_API_BASE_URL || "/api";

type RequestOptions = {
  method?: string;
  body?: unknown;
  headers?: Record<string, string>;
};

export class ApiError extends Error {
  status: number;

  constructor(message: string, status: number) {
    super(message);
    this.status = status;
  }
}

async function request<T>(path: string, options: RequestOptions = {}): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    method: options.method || "GET",
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    body: options.body ? JSON.stringify(options.body) : undefined,
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new ApiError(detail || "Request failed", response.status);
  }

  return response.json() as Promise<T>;
}

export type Release = {
  slug: string;
  upc: string;
  artist: string;
  title: string;
  release_date: string;
  cover_url?: string | null;
};

export type AdminStats = {
  releases: number;
  presaves: number;
  unique_users: number;
};

export async function createReleaseFromUpc(
  upc: string,
  extra?: {
    artist?: string;
    title?: string;
    release_date?: string;
    cover_url?: string | null;
  }
) {
  return request<{ slug: string; release: Release }>("/releases/from-upc", {
    method: "POST",
    body: { upc, ...(extra || {}) },
  });
}

export async function fetchRelease(slug: string) {
  return request<Release>(`/releases/${slug}`);
}

export async function fetchPresaveCount(slug: string) {
  return request<{ count: number }>(`/releases/${slug}/presaves/count`);
}

export async function getAdminStats(token: string) {
  return request<AdminStats>("/admin/stats", {
    headers: {
      "x-admin-token": token,
    },
  });
}
