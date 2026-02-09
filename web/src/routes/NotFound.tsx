import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <div className="page">
      <section className="section">
        <div className="section-header">
          <h2>Страница не найдена</h2>
          <p>Похоже, здесь ничего нет. Вернемся домой?</p>
        </div>
        <Link className="btn btn-primary" to="/">
          На главную
        </Link>
      </section>
    </div>
  );
}
