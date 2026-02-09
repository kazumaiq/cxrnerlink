import httpx
from fastapi import Request

from ..core.cache import TTLCache


def get_http_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.http_client


def get_mb_cache(request: Request) -> TTLCache:
    return request.app.state.mb_cache
