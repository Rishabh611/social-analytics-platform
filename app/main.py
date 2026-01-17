from fastapi import FastAPI
from pydantic import BaseModel, Field
import uuid
from datetime import datetime, UTC
from typing import Any

class EventCreate(BaseModel):
    event_type: str = Field(..., example="sign in")
    user_id: str = Field(..., example="user_123")
    timestamp: datetime = Field(..., example="2024-01-01T12:00:00Z")
    data: dict[str, Any] = Field(default_factory=dict)

class EventResponse(BaseModel):
    status: str = Field(..., example="received")
    event_id: str = Field(..., example="550e8400-e29b-41d4-a716-446655440000")
    received_at: datetime = Field(..., example="2024-01-01T12:00:01Z")

class HealthResponse(BaseModel):
    status: str = Field(..., example="ok")
    timestamp: datetime = Field(..., example="2024-01-01T12:00:00Z")
    service: str = Field(..., example="analytics")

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
    return EventResponse(
        status="received",
        event_id=str(uuid.uuid4()),
        received_at=datetime.now(UTC)
    )