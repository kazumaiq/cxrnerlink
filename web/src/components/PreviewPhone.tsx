import type { Release } from "../lib/api";

type PreviewPhoneProps = {
  release: Release;
};

export default function PreviewPhone({ release }: PreviewPhoneProps) {
  return (
    <div className="preview-phone">
      <div className="phone-notch" />
      <div className="phone-content">
        <div className="phone-cover">
          {release.cover_url ? (
            <img
              src={release.cover_url}
              alt={`${release.title} cover`}
              loading="lazy"
              decoding="async"
            />
          ) : (
            <div className="release-cover placeholder">No cover</div>
          )}
        </div>
        <div className="phone-meta">
          <h3>{release.title}</h3>
          <p>{release.artist}</p>
          <span>{release.release_date}</span>
        </div>
        <div className="phone-actions">
          <button className="btn btn-ghost">Слушать</button>
          <button className="btn btn-primary">Presave</button>
        </div>
      </div>
    </div>
  );
}
