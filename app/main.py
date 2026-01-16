from fastapi import FastAPI
from pydantic import BaseModel
import uuid

class Event(BaseModel):
    event_id: str = str(uuid.uuid4())
    event_type: str

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/events/ingest")
async def ingest_event(event: Event):
    return {"status": "accepted", "event_id": event.event_id}