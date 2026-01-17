from fastapi import FastAPI
from pydantic import BaseModel, Field
import uuid
from datetime import datetime, UTC
from typing import Any

class EventCreate(BaseModel):
    event_type: str = Field(..., description="Type of event")
    user_id: str = Field(..., description="User ID")
    timestamp: datetime = Field(..., description="Event timestamp")
    data: dict[str, Any] = Field(default_factory=dict, description="Event metadate")

class EventResponse(BaseModel):
    status: str = Field(..., description="Event processing status")
    event_id: str = Field(..., description="Event identifier")
    received_at: datetime = Field(..., description="Event received timestamp")

class HealthResponse(BaseModel):
    status: str = Field(..., description="Service health status")
    timestamp: datetime = Field(..., description="Timestamp of health check")
    service: str = Field(..., description="Service Name")

app = FastAPI(
    title="Social Analytics Platform",
    description="Real time event-driven social media analytics",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="OK",
        timestamp=datetime.now(UTC),
        service="analytics"
    )

@app.post("/events/ingest", response_model=EventResponse, status_code=202)
async def ingest_event(event: EventCreate):
    event_id = str(uuid.uuid4())
    received_at = datetime.now(UTC)
    
    # 👈 ADD THIS LOGGING BLOCK
    print(f"\n{'='*60}")
    print(f"📥 EVENT RECEIVED")
    print(f"{'='*60}")
    print(f"  Event ID:    {event_id}")
    print(f"  Type:        {event.event_type}")
    print(f"  User ID:     {event.user_id}")
    print(f"  Timestamp:   {event.timestamp.isoformat()}")
    print(f"  Received At: {received_at.isoformat()}")
    print(f"  Data:        {event.data}")
    print(f"{'='*60}\n")
    return EventResponse(
        status="received",
        event_id=event_id,
        received_at=received_at
    )