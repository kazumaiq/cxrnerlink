from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session

from ...db import repository
from ...db.models import Release
from ...db.session import get_session
from ...schemas.presave import PresaveRequest, PresaveResponse
from ...schemas.release import ReleaseCreateFromUPC, ReleaseCreateResponse, ReleaseOut
from ...services.musicbrainz import fetch_release_by_upc
from ...services.slug import create_unique_slug, is_valid_slug
from ..deps import get_http_client, get_mb_cache

router = APIRouter(prefix="/releases", tags=["releases"])


@router.post("/from-upc", response_model=ReleaseCreateResponse)
async def create_release_from_upc(
    payload: ReleaseCreateFromUPC,
    session: Session = Depends(get_session),
    http_client=Depends(get_http_client),
    cache=Depends(get_mb_cache),
):
    existing = repository.get_release_by_upc(session, payload.upc)
    if existing:
        return ReleaseCreateResponse(slug=existing.slug, release=ReleaseOut.model_validate(existing))

    release_data = await fetch_release_by_upc(payload.upc, http_client, cache)
    if not release_data:
        if payload.artist and payload.title:
            artist = payload.artist.strip()
            title = payload.title.strip()
            release_date = (payload.release_date or "Unknown").strip()
            if not artist:
                artist = "Unknown"
            if not title:
                title = "Unknown"
            if not release_date:
                release_date = "Unknown"
            release_data = {
                "artist": artist,
                "title": title,
                "release_date": release_date,
                "cover_url": payload.cover_url,
            }
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Release not found")

    slug = create_unique_slug(session, release_data["artist"], release_data["title"])
    release = Release(
        slug=slug,
        upc=payload.upc,
        artist=release_data["artist"],
        title=release_data["title"],
        release_date=release_data["release_date"],
        cover_url=release_data.get("cover_url"),
    )
    repository.create_release(session, release)

    return ReleaseCreateResponse(slug=slug, release=ReleaseOut.model_validate(release))


@router.get("/{slug}", response_model=ReleaseOut)
async def get_release(slug: str, response: Response, session: Session = Depends(get_session)):
    if not is_valid_slug(slug):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid slug")
    release = repository.get_release_by_slug(session, slug)
    if not release:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Release not found")
    response.headers["Cache-Control"] = "public, max-age=60"
    return ReleaseOut.model_validate(release)


@router.post("/{slug}/presave", response_model=PresaveResponse)
async def presave_release(
    slug: str,
    payload: PresaveRequest,
    session: Session = Depends(get_session),
):
    if not is_valid_slug(slug):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid slug")
    release = repository.get_release_by_slug(session, slug)
    if not release:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Release not found")

    count = repository.ensure_presave(session, slug, payload.telegram_user_id)
    return PresaveResponse(message="Presaved successfully", count=count)


@router.get("/{slug}/presaves/count")
async def presave_count(slug: str, response: Response, session: Session = Depends(get_session)):
    if not is_valid_slug(slug):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid slug")
    release = repository.get_release_by_slug(session, slug)
    if not release:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Release not found")
    response.headers["Cache-Control"] = "public, max-age=30"
    return {"count": repository.count_presaves(session, slug)}
