import { useState } from "react";

import ModerationTable from "../components/ModerationTable";
import StateBlock from "../components/StateBlock";

const initialItems = [
  {
    id: "rel-1",
    title: "Nocturnal Drift",
    artist: "Kara V",
    reason: "Обложка требует проверки прав",
    status: "pending",
  },
  {
    id: "rel-2",
    title: "Silverline",
    artist: "Pulse Atlas",
    reason: "Подозрение на дубль релиза",
    status: "pending",
  },
];

export default function ModerationDashboard() {
  const [items, setItems] = useState(initialItems);

  const handleUpdate = (id: string, status: "pending" | "approved" | "rejected") => {
    setItems((prev) => prev.map((item) => (item.id === id ? { ...item, status } : item)));
  };

  return (
    <div className="page">
      <section className="section">
        <div className="section-header">
          <h2>Moderation Dashboard</h2>
          <p>Контроль релизов, спорных кейсов и качества метаданных.</p>
        </div>
        {items.length === 0 ? (
          <StateBlock
            title="Очередь пуста"
            description="Сейчас нет релизов, требующих модерации."
            tone="empty"
          />
        ) : (
          <ModerationTable items={items} onUpdate={handleUpdate} />
        )}
      </section>
    </div>
  );
}
