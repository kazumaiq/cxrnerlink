import { useMemo, useState } from "react";

import { Release, createReleaseFromUpc } from "../lib/api";

const previewPlatforms = [
  { label: "Spotify", color: "#1DB954" },
  { label: "Apple Music", color: "#fa2f3a" },
  { label: "YouTube Music", color: "#ff0033" },
  { label: "Deezer", color: "#ff0092" },
];

export default function ReleaseGenerator() {
  const [upc, setUpc] = useState("");
  const [artist, setArtist] = useState("");
  const [title, setTitle] = useState("");
  const [coverUrl, setCoverUrl] = useState<string | null>(null);
  const [localCover, setLocalCover] = useState<string | null>(null);
  const [slug, setSlug] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [linksOpen, setLinksOpen] = useState(false);

  const previewCover = localCover || coverUrl;
  const previewArtist = artist || "Имя артиста";
  const previewTitle = title || "Название релиза";

  const handleFetch = async () => {
    if (!/^\d{12,14}$/.test(upc.trim())) {
      setError("UPC должен содержать 12–14 цифр.");
      return;
    }

    setLoading(true);
    setError(null);
    try {
      const data = await createReleaseFromUpc(upc.trim(), {
        artist: artist || undefined,
        title: title || undefined,
      });
      const release: Release = data.release;
      setSlug(data.slug || release.slug);
      setArtist(release.artist || "");
      setTitle(release.title || "");
      setCoverUrl(release.cover_url || null);
    } catch {
      setError(
        "Не удалось найти релиз в MusicBrainz. Можно ввести данные вручную и повторить поиск."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleCoverChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;
    const objectUrl = URL.createObjectURL(file);
    setLocalCover(objectUrl);
  };

  const handleGenerate = () => {
    if (!slug) {
      setError("Сначала подтяни релиз по UPC.");
      return;
    }
    window.open(`/release/${slug}`, "_blank");
  };

  const handlePreview = () => {
    if (!slug) {
      setError("Нет релиза для предпросмотра.");
      return;
    }
    window.open(`/release/${slug}`, "_blank");
  };

  return (
    <div className="panel-shell">
      <header className="panel-header">
        <div className="brand-block">
          <div className="brand-icon">∞</div>
          <span>CXRNER LINK</span>
        </div>
        <div className="nav-pill">admin</div>
        <div className="panel-actions">
          <button className="nav-button nav-button--accent">Отправить релиз</button>
          <button className="nav-button">О лейбле</button>
          <button className="nav-button">Поддержать</button>
          <button className="nav-button">Кабинет</button>
          <button className="nav-button">Админ</button>
          <button className="nav-button">Выход</button>
        </div>
      </header>

      <div className="panel-title">Создавай красивые мульти-ссылки для своих релизов</div>

      <div className="panel-grid">
        <section className="panel-card">
          <div className="panel-card__title">Настройки релиза</div>

          <div className="form-field">
            <label>UPC код релиза</label>
            <div className="input-row">
              <input
                value={upc}
                onChange={(event) => setUpc(event.target.value)}
                placeholder="Введите UPC код (например: 5054197573125)"
                inputMode="numeric"
              />
              <button className="icon-button" onClick={handleFetch} disabled={loading}>
                {loading ? "..." : "Поиск"}
              </button>
            </div>
          </div>

          <div className="form-field">
            <label>Имя артиста</label>
            <input
              value={artist}
              onChange={(event) => setArtist(event.target.value)}
              placeholder="Например: CXRNER"
            />
          </div>

          <div className="form-field">
            <label>Название релиза</label>
            <input
              value={title}
              onChange={(event) => setTitle(event.target.value)}
              placeholder="Например: Midnight Dreams"
            />
          </div>

          <div className="form-field">
            <label>Обложка релиза</label>
            <label className="upload-drop">
              <input type="file" accept="image/*" onChange={handleCoverChange} />
              <div>Перетащи обложку сюда или кликни для выбора</div>
            </label>
          </div>

          <div className="form-field">
            <button
              className="toggle-row"
              type="button"
              onClick={() => setLinksOpen((prev) => !prev)}
            >
              Ссылки на платформы (необязательно)
              <span className={linksOpen ? "arrow arrow--open" : "arrow"}>▾</span>
            </button>
            {linksOpen ? (
              <div className="link-fields">
                <input placeholder="Spotify" />
                <input placeholder="Apple Music" />
                <input placeholder="YouTube Music" />
                <input placeholder="Deezer" />
              </div>
            ) : null}
          </div>

          {error ? <div className="form-error">{error}</div> : null}

          <div className="action-row">
            <button className="primary-button" onClick={handleGenerate}>
              Сгенерировать
            </button>
            <button className="ghost-button" onClick={handlePreview}>
              Предпросмотр
            </button>
          </div>
        </section>

        <section className="panel-card">
          <div className="panel-card__title">Предпросмотр страницы</div>
          <div className="phone-preview">
            <div className="phone-notch" />
            <div className="phone-cover">
              {previewCover ? <img src={previewCover} alt="cover" /> : <div className="cover-placeholder" />}
            </div>
            <div className="phone-meta">
              <div className="phone-artist">{previewArtist}</div>
              <div className="phone-title">{previewTitle}</div>
            </div>
            <div className="phone-links">
              {previewPlatforms.map((platform) => (
                <div key={platform.label} className="phone-link">
                  <span className="dot" style={{ background: platform.color }} />
                  {platform.label}
                  <span className="arrow">›</span>
                </div>
              ))}
            </div>
          </div>
        </section>
      </div>
    </div>
  );
}
