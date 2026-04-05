import { useState } from "react";
import { auditUrl } from "./api";
import defaultData from "./data/auditData";
import Header from "./components/Header";
import UrlForm from "./components/UrlForm";
import AuditResults from "./components/AuditResults";
import "./App.css";

function App() {
  const [result, setResult] = useState(defaultData);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(url) {
    setLoading(true);
    setError("");
    try {
      const data = await auditUrl(url);
      setResult(data);
    } catch (err) {
      setError(err.message || "Something went wrong. Is the API running on :8000?");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <Header />

      <main className="main">
        <UrlForm onSubmit={handleSubmit} loading={loading} />

        {error && (
          <div className="error-box">
            <strong>Error:</strong> {error}
          </div>
        )}

        {loading && (
          <div className="loading-box">
            Fetching and analysing page...
          </div>
        )}

        {!loading && result && <AuditResults data={result} />}
      </main>

      <footer className="footer">
        <span>GEO Audit API — FastAPI + BeautifulSoup</span>
        <span>POST /audit → JSON</span>
      </footer>
    </div>
  );
}

export default App;