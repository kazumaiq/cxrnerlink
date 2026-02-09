from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Release(SQLModel, table=True):
    slug: str = Field(primary_key=True, index=True)
    upc: str = Field(index=True, unique=True)
    artist: str
    title: str
    release_date: str
    cover_url: str | None = None
    created_at: datetime = Field(default_factory=utc_now)


class Presave(SQLModel, table=True):
    __table_args__ = (UniqueConstraint("release_slug", "telegram_user_id"),)

    id: Optional[int] = Field(default=None, primary_key=True)
    release_slug: str = Field(foreign_key="release.slug", index=True)
    telegram_user_id: int = Field(index=True)
    created_at: datetime = Field(default_factory=utc_now)
