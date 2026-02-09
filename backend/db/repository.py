from __future__ import annotations

from sqlalchemy import func
from sqlmodel import Session, select

from .models import Presave, Release


def get_release_by_slug(session: Session, slug: str) -> Release | None:
    return session.exec(select(Release).where(Release.slug == slug)).first()


def get_release_by_upc(session: Session, upc: str) -> Release | None:
    return session.exec(select(Release).where(Release.upc == upc)).first()


def create_release(session: Session, release: Release) -> Release:
    session.add(release)
    session.commit()
    session.refresh(release)
    return release


def ensure_presave(session: Session, slug: str, telegram_user_id: int) -> int:
    existing = session.exec(
        select(Presave).where(
            Presave.release_slug == slug,
            Presave.telegram_user_id == telegram_user_id,
        )
    ).first()
    if not existing:
        session.add(Presave(release_slug=slug, telegram_user_id=telegram_user_id))
        session.commit()

    return count_presaves(session, slug)


def count_presaves(session: Session, slug: str) -> int:
    return session.exec(
        select(func.count()).select_from(Presave).where(Presave.release_slug == slug)
    ).one()


def admin_stats(session: Session) -> dict[str, int]:
    release_count = session.exec(select(func.count()).select_from(Release)).one()
    presave_count = session.exec(select(func.count()).select_from(Presave)).one()
    unique_users = session.exec(
        select(func.count(func.distinct(Presave.telegram_user_id)))
    ).one()
    return {
        "releases": release_count,
        "presaves": presave_count,
        "unique_users": unique_users,
    }
