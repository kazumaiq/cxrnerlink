import { Link } from "react-router-dom";

export default function Home() {
  return (
    <div className="page">
      <section className="hero">
        <div className="hero-content">
          <p className="eyebrow">Release intelligence</p>
          <h1>Ускоряем запуск релизов и пресейвы без лишней ручной работы</h1>
          <p className="hero-lead">
            CXRNER LINK связывает релизы, пресейвы и Telegram-бота в единую систему: генерация страниц,
            аналитика и модерация контента — в одном месте.
          </p>
          <div className="hero-actions">
            <Link className="btn btn-primary" to="/generator">
              Создать релиз
            </Link>
            <Link className="btn btn-ghost" to="/moderation">
              Открыть модерацию
            </Link>
          </div>
        </div>
        <div className="hero-panel">
          <div className="hero-card">
            <div className="hero-card-title">Live Ops</div>
            <div className="hero-card-value">99.95%</div>
            <div className="hero-card-sub">uptime / last 30 days</div>
          </div>
          <div className="hero-card hero-card--accent">
            <div className="hero-card-title">Presaves</div>
            <div className="hero-card-value">+27%</div>
            <div className="hero-card-sub">conversion week over week</div>
          </div>
          <div className="hero-card">
            <div className="hero-card-title">Automation</div>
            <div className="hero-card-value">8x</div>
            <div className="hero-card-sub">faster link generation</div>
          </div>
        </div>
      </section>

      <section className="feature-grid">
        <div className="feature-card" style={{ animationDelay: "0ms" }}>
          <h3>Release generator</h3>
          <p>Подтягиваем релизы по UPC, собираем превью, готовим лендинг.</p>
        </div>
        <div className="feature-card" style={{ animationDelay: "120ms" }}>
          <h3>Moderation cockpit</h3>
          <p>Фиксируем спорные релизы, управляем статусами и комментариями.</p>
        </div>
        <div className="feature-card" style={{ animationDelay: "240ms" }}>
          <h3>Admin control</h3>
          <p>Статистика пресейвов, воронки и активность аудитории.</p>
        </div>
      </section>
    </div>
  );
}
