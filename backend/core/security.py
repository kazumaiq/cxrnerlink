from fastapi import Depends, HTTPException, Request, status

from .config import settings


def require_admin_token(request: Request) -> None:
    if not settings.admin_token:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="ADMIN_TOKEN is not configured",
        )

    token = request.headers.get("x-admin-token") or request.headers.get("authorization")
    if token and token.lower().startswith("bearer "):
        token = token[7:]

    if not token or token != settings.admin_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
