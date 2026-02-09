import type { ReactNode } from "react";

type StateBlockProps = {
  title: string;
  description: string;
  tone?: "error" | "empty" | "info";
  action?: ReactNode;
};

export default function StateBlock({ title, description, tone = "info", action }: StateBlockProps) {
  return (
    <div className={`state-block state-block--${tone}`}>
      <div>
        <h3>{title}</h3>
        <p>{description}</p>
      </div>
      {action ? <div className="state-action">{action}</div> : null}
    </div>
  );
}
