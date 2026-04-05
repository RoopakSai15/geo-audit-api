import { useState } from "react";

function StatusIcon({ status }) {
  const map = {
    present: { symbol: "✓", color: "#16a34a", bg: "#f0fdf4" },
    missing: { symbol: "✗", color: "#dc2626", bg: "#fef2f2" },
    partial: { symbol: "~", color: "#d97706", bg: "#fffbeb" },
  };
  const s = map[status] || map.partial;
  return (
    <span
      className="status-icon"
      style={{ color: s.color, background: s.bg }}
    >
      {s.symbol}
    </span>
  );
}

function SignalRow({ signal }) {
  const [open, setOpen] = useState(false);

  const impactColor = {
    high: "#dc2626",
    medium: "#d97706",
    low: "#16a34a",
  }[signal.impact] || "#64748b";

  return (
    <div className="signal-row" onClick={() => setOpen(!open)}>
      <div className="signal-row-top">
        <StatusIcon status={signal.status} />
        <span className="signal-name">{signal.signal}</span>
        <span className="impact-badge" style={{ color: impactColor }}>
          {signal.impact}
        </span>
        <span className="chevron">{open ? "▲" : "▼"}</span>
      </div>
      {open && (
        <p className="signal-detail">{signal.detail}</p>
      )}
    </div>
  );
}

function SignalList({ signals }) {
  const sorted = [...signals].sort((a, b) => {
    const order = { missing: 0, partial: 1, present: 2 };
    return order[a.status] - order[b.status];
  });

  return (
    <div className="card">
      <h2 className="section-title">GEO Signals</h2>
      <div className="signal-list">
        {sorted.map((s, i) => (
          <SignalRow key={i} signal={s} />
        ))}
      </div>
    </div>
  );
}

export default SignalList;