import { useEffect, useState } from "react";

import AdminCards from "../components/AdminCards";
import Skeleton from "../components/Skeleton";
import StateBlock from "../components/StateBlock";
import { AdminStats, getAdminStats } from "../lib/api";

export default function AdminPanel() {
  const [token, setToken] = useState(() => sessionStorage.getItem("adminToken") || "");
  const [stats, setStats] = useState<AdminStats | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadStats = async () => {
    if (!token) {
      setError("Введите admin token.");
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const data = await getAdminStats(token);
      setStats(data);
      sessionStorage.setItem("adminToken", token);
    } catch {
      setError("Не удалось загрузить статистику. Проверь токен.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (token) {
      loadStats();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return (
    <div className="page">
      <section className="section">
        <div className="section-header">
          <h2>Admin Control</h2>
          <p>Доступ к метрикам и оперативному контролю.</p>
        </div>

        <div className="admin-auth">
          <input
            value={token}
            onChange={(event) => setToken(event.target.value)}
            placeholder="Admin token"
            type="password"
          />
          <button className="btn btn-primary" onClick={loadStats} disabled={loading}>
            {loading ? "Загрузка..." : "Загрузить"}
          </button>
        </div>
      </section>

      <section className="section">
        {loading ? (
          <div className="admin-skeleton">
            <Skeleton className="skeleton-card" />
            <Skeleton className="skeleton-card" />
            <Skeleton className="skeleton-card" />
          </div>
        ) : stats ? (
          <AdminCards stats={stats} />
        ) : error ? (
          <StateBlock title="Ошибка" description={error} tone="error" />
        ) : (
          <StateBlock
            title="Нет данных"
            description="Введите admin token, чтобы увидеть статистику."
            tone="empty"
          />
        )}
      </section>
    </div>
  );
}
