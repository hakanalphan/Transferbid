from fastapi import FastAPI
import os

app = FastAPI(title="TransferBid Public SEO/GEO Service")

REDIS_URL = os.getenv("REDIS_URL")

@app.get("/health")
def health():
    return {
        "ok": True,
        "service": "fastapi",
        "redis_enabled": bool(REDIS_URL),
    }
@app.get("/")
def root():
    return {"service": "fastapi", "status": "ok"}