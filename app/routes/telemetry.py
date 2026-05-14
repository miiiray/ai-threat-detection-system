from fastapi import APIRouter
from app.schemas import TelemetryInput
from app.ai_engine import detect_threat

router = APIRouter()

@router.post("/telemetry")
def telemetry(data: TelemetryInput):
    result = detect_threat(data)
    return result