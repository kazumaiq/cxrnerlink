from __future__ import annotations

from contextlib import asynccontextmanager
import logging
import time

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.router import api_router
from .core.cache import TTLCache
from .core.config import settings
from .core.logging import configure_logging
from .core.rate_limit import RateLimitMiddleware
from .db.session import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging(settings.log_level)
    init_db()

    app.state.mb_cache = TTLCache(ttl_seconds=settings.cache_ttl_seconds)
    app.state.http_client = httpx.AsyncClient(
        timeout=settings.request_timeout_seconds,
        headers={
            "User-Agent": settings.musicbrainz_user_agent,
            "Accept": "application/json",
        },
    )
    yield
    await app.state.http_client.aclose()


app = FastAPI(title="CXRNER Link API", lifespan=lifespan)
logger = logging.getLogger("cxrner.api")

cors_origins = settings.cors_origins_list()

if cors_origins or settings.cors_allow_origin_regex:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins,
        allow_origin_regex=settings.cors_allow_origin_regex,
        allow_credentials=True,
        allow_methods=["*"] ,
        allow_headers=["*"],
    )

app.add_middleware(
    RateLimitMiddleware,
    max_requests=settings.rate_limit_per_minute,
    window_seconds=60,
    excluded_paths={"/health", f"{settings.api_prefix}/health"},
)

@app.middleware("http")
async def log_requests(request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start) * 1000
    logger.info(
        "%s %s -> %s (%.2fms)",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response

app.include_router(api_router, prefix=settings.api_prefix)


@app.get("/")
async def root():
    return {"name": "CXRNER Link API", "status": "ok"}


@app.get("/health")
async def health_root():
    return {"status": "ok"}
