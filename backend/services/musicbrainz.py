from __future__ import annotations

import logging
from typing import Any

import httpx

from ..core.cache import TTLCache

logger = logging.getLogger(__name__)

MUSICBRAINZ_URL = "https://musicbrainz.org/ws/2/release/"
COVERART_URL = "https://coverartarchive.org/release/{}/front"


async def fetch_release_by_upc(
    upc: str,
    http_client: httpx.AsyncClient,
    cache: TTLCache,
) -> dict[str, Any] | None:
    cache_key = f"upc:{upc}"
    cached = await cache.get(cache_key)
    if cached:
        return cached

    params = {"query": f"barcode:{upc}", "fmt": "json"}
    try:
        response = await http_client.get(MUSICBRAINZ_URL, params=params)
        response.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning("MusicBrainz request failed: %s", exc)
        return None

    data = response.json()
    releases = data.get("releases") or []
    if not releases:
        return None

    release = releases[0]
    mbid = release.get("id")
    title = release.get("title") or "Unknown"
    artist_credit = release.get("artist-credit") or []
    if artist_credit:
        credit = artist_credit[0]
        artist = credit.get("name") or (credit.get("artist") or {}).get("name") or "Unknown"
    else:
        artist = "Unknown"
    release_date = release.get("date") or "Unknown"

    cover_url = None
    if mbid:
        try:
            cover_response = await http_client.get(
                COVERART_URL.format(mbid),
                follow_redirects=True,
            )
            if cover_response.status_code == 200:
                cover_url = str(cover_response.url)
        except httpx.HTTPError as exc:
            logger.info("Cover art not found: %s", exc)

    payload = {
        "artist": artist,
        "title": title,
        "release_date": release_date,
        "cover_url": cover_url,
    }

    await cache.set(cache_key, payload)
    return payload
