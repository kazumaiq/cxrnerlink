const API_URL = 'https://your-backend-url';

document.addEventListener('DOMContentLoaded', () => {
  const params = new URLSearchParams(window.location.search);
  const slug = params.get('slug');
  if (!slug) return;

  loadRelease(slug);

  const presaveBtn = document.getElementById('presave-btn');
  if (presaveBtn) {
    presaveBtn.onclick = () => {
      window.location.href = `https://t.me/CXRNERlinkBot?start=presave_${slug}`;
    };
  }
});

async function loadRelease(slug) {
  const res = await fetch(`${API_URL}/release/${slug}`);
  if (!res.ok) return;

  const data = await res.json();

  document.getElementById('artist').innerText = data.artist;
  document.getElementById('title').innerText = data.title;
  document.getElementById('release-date').innerText = data.release_date;

  if (data.cover_url) {
    const cover = document.getElementById('cover');
    cover.src = data.cover_url;
    cover.style.display = 'block';
  }
}