from pydantic import BaseModel

class TelemetryInput(BaseModel):
    speed: float
    altitude: float
    temperature: float
    battery: float