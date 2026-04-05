import { useState } from "react";

function SchemaBlock({ schema }) {
  const [copied, setCopied] = useState(false);
  const text = JSON.stringify(schema, null, 2);

  function handleCopy() {
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  return (
    <div className="card">
      <div className="schema-header">
        <h2 className="section-title">Recommended JSON-LD</h2>
        <button className="copy-btn" onClick={handleCopy}>
          {copied ? "✓ Copied" : "Copy"}
        </button>
      </div>
      <p className="schema-hint">
        Paste this inside a{" "}
        <code>&lt;script type="application/ld+json"&gt;</code> tag in your page's{" "}
        <code>&lt;head&gt;</code>.
      </p>
      <pre className="json-block">{text}</pre>
    </div>
  );
}

export default SchemaBlock;