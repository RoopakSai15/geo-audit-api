function Header() {
  return (
    <header className="header">
      <div className="header-inner">
        <div className="logo-area">
          <div className="logo-icon">◎</div>
          <div>
            <div className="logo-title">GEO Audit</div>
            <div className="logo-sub">Generative Engine Optimization</div>
          </div>
        </div>
        <div className="api-badge">
          <div className="dot" />
          API running on :8000
        </div>
      </div>
    </header>
  );
}

export default Header;