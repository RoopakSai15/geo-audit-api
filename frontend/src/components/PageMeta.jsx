function PageMeta({ data }) {
  return (
    <div className="card">
      <h2 className="section-title">Page Metadata</h2>

      <div className="meta-row">
        <span className="meta-label">Title</span>
        <span className="meta-value">{data.page_title || "Not found"}</span>
        {data.page_title && (
          <span className="meta-hint">
            {data.page_title.length} chars
            {data.page_title.length < 30 || data.page_title.length > 65
              ? " — outside ideal 30–65 range"
              : " — good length"}
          </span>
        )}
      </div>

      <div className="meta-row">
        <span className="meta-label">Meta description</span>
        <span className="meta-value">{data.meta_description || "Not found"}</span>
        {data.meta_description && (
          <span className="meta-hint">{data.meta_description.length} chars</span>
        )}
      </div>

      <div className="meta-row">
        <span className="meta-label">Headings found</span>
        <div className="headings-list">
          {data.headings.map((h, i) => (
            <div key={i} className="heading-item">
              <span className="heading-tag">{i === 0 ? "H1" : "H2"}</span>
              {h}
            </div>
          ))}
        </div>
      </div>

      <div className="meta-row">
        <span className="meta-label">Page type</span>
        <span className="type-badge">{data.page_type}</span>
      </div>
    </div>
  );
}

export default PageMeta;