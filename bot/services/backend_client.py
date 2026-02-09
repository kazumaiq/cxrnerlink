from __future__ import annotations

import asyncio
import logging
from typing import Any

import httpx

from config import BACKEND_TIMEOUT, BACKEND_URL

logger = logging.getLogger(__name__)

_client: httpx.AsyncClient | None = None


def init_client() -> None:
    global _client
    if _client is None:
        _client = httpx.AsyncClient(base_url=BACKEND_URL, timeout=BACKEND_TIMEOUT)


async def close_client() -> None:
    global _client
    if _client is not None:
        await _client.aclose()
        _client = None


def get_client() -> httpx.AsyncClient:
    if _client is None:
        raise RuntimeError("HTTP client is not initialized")
    return _client


async def request_json(method: str, path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    client = get_client()
    last_error: Exception | None = None
    normalized_path = path.lstrip("/")

    for attempt in range(2):
        try:
            response = await client.request(method, normalized_path, json=payload)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as exc:
            logger.warning("Backend returned %s for %s %s", exc.response.status_code, method, path)
            raise
        except (httpx.TimeoutException, httpx.RequestError) as exc:
            last_error = exc
            logger.warning("Backend request failed (attempt %s): %s", attempt + 1, exc)
            await asyncio.sleep(0.2 * (attempt + 1))

    raise last_error or RuntimeError("Backend request failed")
