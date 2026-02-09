import type { AdminStats } from "../lib/api";

type AdminCardsProps = {
  stats: AdminStats;
};

export default function AdminCards({ stats }: AdminCardsProps) {
  const cards = [
    { label: "Релизы", value: stats.releases },
    { label: "Пресейвы", value: stats.presaves },
    { label: "Уникальные пользователи", value: stats.unique_users },
  ];

  return (
    <div className="admin-cards">
      {cards.map((card) => (
        <div key={card.label} className="admin-card">
          <div className="admin-card-label">{card.label}</div>
          <div className="admin-card-value">{card.value}</div>
        </div>
      ))}
    </div>
  );
}
