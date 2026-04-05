const API_BASE = "http://localhost:8000";

// Calls POST /audit on the FastAPI backend
// Returns the audit result object or throws an error with a message
export async function auditUrl(url) {
  const response = await fetch(`${API_BASE}/audit`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url }),
  });

  if (!response.ok) {
    // Try to get the error detail from FastAPI's response body
    let detail = `Server error (${response.status})`;
    try {
      const data = await response.json();
      detail = data.detail || detail;
    } catch {
      // response wasn't JSON, keep the default message
    }
    throw new Error(detail);
  }

  return response.json();
}