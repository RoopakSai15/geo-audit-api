import ScoreCard from "./ScoreCard";
import PageMeta from "./PageMeta";
import SignalList from "./SignalList";
import SchemaBlock from "./SchemaBlock";
import Recommendations from "./Recommendations";

function AuditResults({ data }) {
  return (
    <div className="results">
      {/* Audited URL */}
      <div className="card url-bar">
        <span className="url-label">Audited URL</span>
        <a
          href={data.url}
          target="_blank"
          rel="noopener noreferrer"
          className="url-link"
        >
          {data.url} ↗
        </a>
      </div>

      <ScoreCard score={data.geo_score} signals={data.geo_signals} />
      <PageMeta data={data} />
      <SignalList signals={data.geo_signals} />
      <SchemaBlock schema={data.recommended_schema} />
      <Recommendations recommendations={data.recommendations} />
    </div>
  );
}

export default AuditResults;