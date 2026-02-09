from fastapi import APIRouter

from .routes import admin, health, releases

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(releases.router)
api_router.include_router(admin.router)
