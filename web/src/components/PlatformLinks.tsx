type PlatformLinksProps = {
  query: string;
};

const platforms = [
  {
    label: "Spotify",
    url: (q: string) => `https://open.spotify.com/search/${encodeURIComponent(q)}`,
  },
  {
    label: "Apple Music",
    url: (q: string) => `https://music.apple.com/us/search?term=${encodeURIComponent(q)}`,
  },
  {
    label: "YouTube Music",
    url: (q: string) => `https://music.youtube.com/search?q=${encodeURIComponent(q)}`,
  },
  {
    label: "Deezer",
    url: (q: string) => `https://www.deezer.com/search/${encodeURIComponent(q)}`,
  },
];

export default function PlatformLinks({ query }: PlatformLinksProps) {
  return (
    <div className="platform-links">
      {platforms.map((platform) => (
        <a
          key={platform.label}
          href={platform.url(query)}
          target="_blank"
          rel="noreferrer"
          className="platform-card"
        >
          {platform.label}
        </a>
      ))}
    </div>
  );
}
