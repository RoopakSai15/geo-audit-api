from fastapi import FastAPI
from routers import audit
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="GEO Audit API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(audit.router, tags=["audit"])


@app.get("/")
def root():
    # Health check
    return {"status": "ok", "message": "GEO Audit api is running"}
