import os
from fastapi import Request
from app.security import verify_signature
from app.repo import insert_message

from app.db import init_db

from fastapi import FastAPI
from fastapi.responses import JSONResponse


app = FastAPI(title="Lyftr Backend Assignment")

@app.get("/health/live")
def health_live():
    return {"status": "live"}

@app.get("/health/ready")
def health_ready():
    try:
        secret = os.getenv("WEBHOOK_SECRET")
        if not secret:
            raise RuntimeError("WEBHOOK_SECRET missing")

        init_db()
        return {"status": "ready"}
    except Exception:
        return JSONResponse(status_code=503, content={"status": "not_ready"})

@app.on_event("startup")
def startup():
    init_db()
@app.post("/webhook")
async def webhook(request: Request):
    body = await request.body()

    secret = os.getenv("WEBHOOK_SECRET", "")
    signature = request.headers.get("X-Signature", "")

    if not secret or not verify_signature(secret, body, signature):
        return JSONResponse(status_code=401, content={"error": "invalid_signature"})

    payload = await request.json()

    # basic validation (avoid crashing)
    required = ["message_id", "from", "to", "timestamp"]
    for k in required:
        if k not in payload:
            return JSONResponse(status_code=400, content={"error": f"missing_{k}"})

    inserted = insert_message(payload)
    return {"status": "ok", "inserted": inserted}
