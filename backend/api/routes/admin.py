from fastapi import APIRouter, Depends
from sqlmodel import Session

from ...core.security import require_admin_token
from ...db import repository
from ...db.session import get_session
from ...schemas.admin import AdminStats

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin_token)])


@router.get("/stats", response_model=AdminStats)
async def get_admin_stats(session: Session = Depends(get_session)):
    return repository.admin_stats(session)
