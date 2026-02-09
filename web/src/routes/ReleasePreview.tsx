import { useEffect, useMemo, useState } from "react";
import { useParams, useSearchParams } from "react-router-dom";

import { Release, fetchRelease } from "../lib/api";
import { TELEGRAM_BOT } from "../lib/constants";

const platformLinks: Record<string, (query: string) => string> = {
  spotify: (query) => `https://open.spotify.com/search/${encodeURIComponent(query)}`,
  apple: (query) => `https://music.apple.com/us/search?term=${encodeURIComponent(query)}`,
  youtube: (query) => `https://music.youtube.com/search?q=${encodeURIComponent(query)}`,
  deezer: (query) => `https://www.deezer.com/search/${encodeURIComponent(query)}`,
};

export default function ReleasePreview() {
  const { slug: routeSlug } = useParams();
  const [searchParams] = useSearchParams();
  const slug = useMemo(() => routeSlug || searchParams.get("slug"), [routeSlug, searchParams]);

  const [release, setRelease] = useState<Release | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [presaveStatus, setPresaveStatus] = useState("");

  useEffect(() => {
    if (!slug) {
      setError("Добавь ?slug=... или открой /release/:slug");
      setLoading(false);
      return;
    }

    let mounted = true;
    setLoading(true);

    fetchRelease(slug)
      .then((releaseData) => {
        if (!mounted) return;
        setRelease(releaseData);
      })
      .catch(() => {
        if (!mounted) return;
        setError("Не удалось загрузить релиз. Попробуй позже.");
      })
      .finally(() => {
        if (!mounted) return;
        setLoading(false);
      });

    return () => {
      mounted = false;
    };
  }, [slug]);

  const handleOpenPlatform = (platform: string) => {
    if (!release) return;
    const query = `${release.artist} ${release.title}`.trim();
    const buildUrl = platformLinks[platform];
    if (!buildUrl) return;
    window.open(buildUrl(query), "_blank");
  };

  const handlePresave = () => {
    if (!slug) return;
    setPresaveStatus("Открываю Telegram...");
    const presaveUrl = `https://t.me/${TELEGRAM_BOT}?start=presave_${slug}`;
    window.location.href = presaveUrl;
  };

  if (loading) {
    return (
      <div className="release-page">
        <div className="container">
          <div id="release-info">
            <h1>Загружаю релиз...</h1>
          </div>
        </div>
      </div>
    );
  }

  if (error || !release) {
    return (
      <div className="release-page">
        <div className="container">
          <div id="release-info">
            <h1>Нет релиза</h1>
            <p>{error || "Неизвестная ошибка"}</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="release-page">
      <div className="container">
        <div id="release-info">
          {release.cover_url ? <img id="cover" src={release.cover_url} alt="Cover" /> : null}
          <h1 id="title">{release.title}</h1>
          <p id="artist">{release.artist}</p>
          <p id="release-date">{release.release_date}</p>
        </div>
        <div id="platforms">
          <h2>Слушать на платформах</h2>
          <div className="platform-cards">
            <div className="card" onClick={() => handleOpenPlatform("spotify")}>
              Spotify
            </div>
            <div className="card" onClick={() => handleOpenPlatform("apple")}>
              Apple Music
            </div>
            <div className="card" onClick={() => handleOpenPlatform("youtube")}>
              YouTube Music
            </div>
            <div className="card" onClick={() => handleOpenPlatform("deezer")}>
              Deezer
            </div>
          </div>
        </div>
        <div id="presave">
          <h2>Presave релиз</h2>
          <button id="presave-btn" onClick={handlePresave}>
            Presave в Telegram
          </button>
          <p id="presave-status">{presaveStatus}</p>
        </div>
      </div>
    </div>
  );
}
