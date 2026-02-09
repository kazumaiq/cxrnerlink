type ModerationItem = {
  id: string;
  title: string;
  artist: string;
  reason: string;
  status: "pending" | "approved" | "rejected";
};

type ModerationTableProps = {
  items: ModerationItem[];
  onUpdate: (id: string, status: ModerationItem["status"]) => void;
};

export default function ModerationTable({ items, onUpdate }: ModerationTableProps) {
  return (
    <div className="moderation-table">
      <div className="table-header">
        <span>Релиз</span>
        <span>Причина</span>
        <span>Статус</span>
        <span>Действия</span>
      </div>
      {items.map((item) => (
        <div key={item.id} className="table-row">
          <div>
            <div className="row-title">{item.title}</div>
            <div className="row-sub">{item.artist}</div>
          </div>
          <div className="row-reason">{item.reason}</div>
          <div className={`row-status row-status--${item.status}`}>{item.status}</div>
          <div className="row-actions">
            <button
              className="btn btn-ghost"
              onClick={() => onUpdate(item.id, "approved")}
              disabled={item.status === "approved"}
            >
              Апрув
            </button>
            <button
              className="btn btn-ghost"
              onClick={() => onUpdate(item.id, "rejected")}
              disabled={item.status === "rejected"}
            >
              Реджект
            </button>
          </div>
        </div>
      ))}
    </div>
  );
}
