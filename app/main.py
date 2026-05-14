from fastapi import FastAPI
from app.routes.telemetry import router

app = FastAPI(
    title="AI Threat Detection System",
    description="Telemetry + AI anomaly detection backend"
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "System is running"}