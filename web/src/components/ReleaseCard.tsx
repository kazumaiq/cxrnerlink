import type { Release } from "../lib/api";

type ReleaseCardProps = {
  release: Release;
  slug?: string;
  onOpenPreview?: () => void;
};

export default function ReleaseCard({ release, slug, onOpenPreview }: ReleaseCardProps) {
  return (
    <article className="release-card">
      <div className="release-media">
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
      <div className="release-body">
        <div className="release-title">{release.title}</div>
        <div className="release-artist">{release.artist}</div>
        <div className="release-date">{release.release_date}</div>
        {slug ? <div className="release-slug">slug: {slug}</div> : null}
      </div>
      {onOpenPreview ? (
        <button className="btn btn-secondary" onClick={onOpenPreview}>
          Открыть превью
        </button>
      ) : null}
    </article>
  );
}
