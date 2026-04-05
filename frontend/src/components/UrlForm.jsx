import { useState } from "react";

function UrlForm({ onSubmit, loading }) {
  const [url, setUrl] = useState("");
  const [error, setError] = useState("");

  function handleSubmit(e) {
    e.preventDefault();
    setError("");

    const trimmed = url.trim();
    if (!trimmed) {
      setError("Please enter a URL.");
      return;
    }
    if (!trimmed.startsWith("http://") && !trimmed.startsWith("https://")) {
      setError("URL must start with http:// or https://");
      return;
    }

    onSubmit(trimmed);
  }

  return (
    <div className="card url-form">
      <h2 className="section-title">Audit a URL</h2>
      <form onSubmit={handleSubmit} className="form-row">
        <input
          type="text"
          className="url-input"
          placeholder="https://example.com"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          disabled={loading}
        />
        <button type="submit" className="submit-btn" disabled={loading}>
          {loading ? "Auditing..." : "Audit"}
        </button>
      </form>
      {error && <p className="form-error">{error}</p>}
    </div>
  );
}

export default UrlForm;