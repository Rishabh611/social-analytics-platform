from fastapi import FastAPI
from pydantic import BaseModel
import uuid
import datetime
from typing import Any

class EventCreate(BaseModel):
    event_type: str
    user_id: str
    timestamp: datetime.datetime
    data: dict[str, Any]

class EventResponse(BaseModel):
    status: str
    event_id: str
    received_at: datetime.datetime

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/events/ingest")
async def ingest_event(event: EventCreate):
    return EventResponse(
        status="received",
        event_id=str(uuid.uuid4()),
        received_at=datetime.datetime.utcnow()
    )