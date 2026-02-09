import httpx

from .core.config import settings

MUSICBRAINZ_URL = "https://musicbrainz.org/ws/2/release/"
COVERART_URL = "https://coverartarchive.org/release/{}/front"


def get_release_by_upc(upc: str):
    headers = {
        "User-Agent": settings.musicbrainz_user_agent,
        "Accept": "application/json",
    }
    with httpx.Client(timeout=settings.request_timeout_seconds, headers=headers) as client:
        response = client.get(MUSICBRAINZ_URL, params={"query": f"barcode:{upc}", "fmt": "json"})
        if response.status_code != 200:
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
            cover_response = client.get(COVERART_URL.format(mbid), follow_redirects=True)
            if cover_response.status_code == 200:
                cover_url = str(cover_response.url)

        return {
            "artist": artist,
            "title": title,
            "release_date": release_date,
            "cover_url": cover_url,
        }
