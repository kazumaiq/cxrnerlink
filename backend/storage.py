"""Deprecated in favor of database-backed storage.

This module remains for backward compatibility with older scripts.
"""

from .services.slug import slugify

releases = {}
presaves = {}


def create_slug(title: str, artist: str) -> str:
    return slugify(f"{artist}-{title}")
