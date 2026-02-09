from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass
from typing import Any


@dataclass
class CacheEntry:
    timestamp: float
    value: Any


class TTLCache:
    def __init__(self, ttl_seconds: int, max_items: int = 1024) -> None:
        self.ttl_seconds = ttl_seconds
        self.max_items = max_items
        self._data: dict[str, CacheEntry] = {}
        self._lock = asyncio.Lock()

    async def get(self, key: str) -> Any | None:
        async with self._lock:
            entry = self._data.get(key)
            if not entry:
                return None
            if time.monotonic() - entry.timestamp > self.ttl_seconds:
                self._data.pop(key, None)
                return None
            return entry.value

    async def set(self, key: str, value: Any) -> None:
        async with self._lock:
            if len(self._data) >= self.max_items:
                oldest_key = min(self._data.items(), key=lambda item: item[1].timestamp)[0]
                self._data.pop(oldest_key, None)
            self._data[key] = CacheEntry(timestamp=time.monotonic(), value=value)
