from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass
from typing import Iterable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


@dataclass
class RateLimitBucket:
    start: float
    count: int


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(
        self,
        app,
        max_requests: int,
        window_seconds: int = 60,
        excluded_paths: Iterable[str] | None = None,
    ) -> None:
        super().__init__(app)
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.excluded_paths = set(excluded_paths or [])
        self._buckets: dict[str, RateLimitBucket] = {}
        self._lock = asyncio.Lock()

    async def dispatch(self, request: Request, call_next):
        if request.url.path in self.excluded_paths:
            return await call_next(request)

        client_ip = _get_client_ip(request)
        bucket_key = f"{client_ip}:{request.url.path}"
        now = time.monotonic()

        async with self._lock:
            bucket = self._buckets.get(bucket_key)
            if not bucket or now - bucket.start >= self.window_seconds:
                bucket = RateLimitBucket(start=now, count=0)
                self._buckets[bucket_key] = bucket
            bucket.count += 1
            if bucket.count > self.max_requests:
                retry_after = max(0, int(self.window_seconds - (now - bucket.start)))
                return JSONResponse(
                    status_code=429,
                    content={"detail": "Rate limit exceeded"},
                    headers={"Retry-After": str(retry_after)},
                )
            if len(self._buckets) > 5000:
                expired = [
                    key
                    for key, entry in self._buckets.items()
                    if now - entry.start >= self.window_seconds
                ]
                for key in expired:
                    self._buckets.pop(key, None)

        response = await call_next(request)
        response.headers["X-RateLimit-Limit"] = str(self.max_requests)
        response.headers["X-RateLimit-Remaining"] = str(max(0, self.max_requests - bucket.count))
        response.headers["X-RateLimit-Reset"] = str(int(bucket.start + self.window_seconds))
        return response


def _get_client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    if request.client:
        return request.client.host
    return "unknown"
