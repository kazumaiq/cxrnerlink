import { NavLink } from "react-router-dom";

const links = [
  { to: "/", label: "Главная" },
  { to: "/generator", label: "Генератор" },
  { to: "/moderation", label: "Модерация" },
  { to: "/admin", label: "Админка" },
];

export default function TopNav() {
  return (
    <header className="top-nav">
      <div className="brand">CXRNER LINK</div>
      <nav className="nav-links">
        {links.map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            className={({ isActive }) =>
              `nav-link ${isActive ? "nav-link--active" : ""}`
            }
          >
            {link.label}
          </NavLink>
        ))}
      </nav>
      <div className="nav-cta">
        <span className="status-dot" />
        <span className="status-text">API Ready</span>
      </div>
    </header>
  );
}
