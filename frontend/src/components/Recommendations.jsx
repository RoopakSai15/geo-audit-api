function Recommendations({ recommendations }) {
  const levelColor = {
    CRITICAL: { bg: "#fef2f2", border: "#dc2626", badge: "#dc2626" },
    HIGH:     { bg: "#fffbeb", border: "#d97706", badge: "#d97706" },
    MEDIUM:   { bg: "#eff6ff", border: "#2563eb", badge: "#2563eb" },
    LOW:      { bg: "#f8fafc", border: "#94a3b8", badge: "#94a3b8" },
  };

  return (
    <div className="card">
      <h2 className="section-title">Recommendations</h2>
      <div className="rec-list">
        {recommendations.map((rec, i) => {
          const match = rec.match(/^\[(CRITICAL|HIGH|MEDIUM|LOW)\]/);
          const level = match ? match[1] : "LOW";
          const text = rec.replace(/^\[(?:CRITICAL|HIGH|MEDIUM|LOW)\]\s*/, "");
          const style = levelColor[level];
          return (
            <div
              key={i}
              className="rec-item"
              style={{ background: style.bg, borderLeft: `3px solid ${style.border}` }}
            >
              <span
                className="rec-badge"
                style={{ background: style.badge }}
              >
                {level}
              </span>
              <p className="rec-text">{text}</p>
            </div>
          );
        })}
      </div>
    </div>
  );
}

export default Recommendations;