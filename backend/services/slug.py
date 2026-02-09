import re

from sqlmodel import Session

from ..db.repository import get_release_by_slug


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def is_valid_slug(value: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9-]{1,120}", value))


def create_unique_slug(session: Session, artist: str, title: str) -> str:
    base = slugify(f"{artist}-{title}") or "release"
    slug = base
    counter = 1
    while get_release_by_slug(session, slug):
        counter += 1
        slug = f"{base}-{counter}"
    return slug
