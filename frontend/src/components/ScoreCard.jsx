function ScoreCard({ score, signals }) {
  const passing = signals.filter((s) => s.status === "present").length;
  const partial = signals.filter((s) => s.status === "partial").length;
  const failing = signals.filter((s) => s.status === "missing").length;

  function scoreColor(score) {
    if (score >= 70) return "#16a34a";
    if (score >= 45) return "#d97706";
    return "#dc2626";
  }

  function scoreLabel(score) {
    if (score >= 70) return "Good";
    if (score >= 45) return "Needs work";
    return "Poor";
  }

  const r = 52;
  const circ = 2 * Math.PI * r;
  const fill = (score / 100) * circ;
  const color = scoreColor(score);

  return (
    <div className="card score-card">
      {/* SVG ring */}
      <div className="ring-wrapper">
        <svg width="128" height="128" style={{ transform: "rotate(-90deg)" }}>
          <circle cx="64" cy="64" r={r} fill="none" stroke="#f1f5f9" strokeWidth="10" />
          <circle
            cx="64" cy="64" r={r} fill="none"
            stroke={color} strokeWidth="10"
            strokeDasharray={`${fill} ${circ}`}
            strokeLinecap="round"
          />
        </svg>
        <div className="ring-label">
          <span className="ring-score" style={{ color }}>{score}</span>
          <span className="ring-text">{scoreLabel(score)}</span>
        </div>
      </div>

      {/* Counts */}
      <div className="score-info">
        <p className="score-subtitle">GEO Readiness Score</p>
        <div className="score-counts">
          <div className="count-item">
            <span className="count-num" style={{ color: "#16a34a" }}>{passing}</span>
            <span className="count-label">Passing</span>
          </div>
          <div className="count-item">
            <span className="count-num" style={{ color: "#d97706" }}>{partial}</span>
            <span className="count-label">Partial</span>
          </div>
          <div className="count-item">
            <span className="count-num" style={{ color: "#dc2626" }}>{failing}</span>
            <span className="count-label">Failing</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ScoreCard;