from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Lyftr Backend Assignment")

@app.get("/health/live")
def health_live():
    return {"status": "live"}

@app.get("/health/ready")
def health_ready():
    return JSONResponse(status_code=503, content={"status": "not_ready"})
