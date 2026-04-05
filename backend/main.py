from fastapi import FastAPI
from routers import audit

app = FastAPI(title="GEO Audit API", version="1.0.0")

app.include_router(audit.router, tags=["audit"])


@app.get("/")
def root():
    # Health check
    return {"status": "ok", "message": "GEO Audit api is running"}
