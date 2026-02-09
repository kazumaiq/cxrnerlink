from __future__ import annotations

import os

from sqlalchemy.engine import make_url
from sqlmodel import Session, SQLModel, create_engine

from ..core.config import settings


connect_args = {}
if settings.database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(settings.database_url, connect_args=connect_args)


def init_db() -> None:
    url = make_url(settings.database_url)
    if url.drivername.startswith("sqlite") and url.database:
        os.makedirs(os.path.dirname(url.database), exist_ok=True)
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
