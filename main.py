from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from domain.telemetry import process_event




app = FastAPI(title="Factory Logistics & Bay Interlock System")



@app.get("/")
def home():
    return {
        "system": app.title,
        "health": "healthy",
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}



class TelemetryEvent(BaseModel):
    event_id: str
    vehicle_id: str
    vehicle_type: str
    event_type: str
    direction: str
    sequence_no: int


@app.post("/api/telemetry/events")
def receive_telemetry(event: TelemetryEvent):
    try:
        return process_event(event.model_dump())
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )