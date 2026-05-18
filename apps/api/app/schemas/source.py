"""Source Registry schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SourceCreate(BaseModel):
    name: str = Field(..., max_length=500)
    url: str | None = None
    source_type: str = Field(..., max_length=100)
    trust_tier: str = Field("low", max_length=20)
    trust_score: float = Field(0.5, ge=0.0, le=1.0)
    fetch_method: str | None = Field(None, max_length=100)
    category: str | None = Field(None, max_length=200)
    description: str | None = None
    fetch_frequency_hours: int | None = None


class SourceUpdate(BaseModel):
    name: str | None = Field(None, max_length=500)
    trust_tier: str | None = Field(None, max_length=20)
    trust_score: float | None = Field(None, ge=0.0, le=1.0)
    is_active: bool | None = None
    description: str | None = None
    fetch_frequency_hours: int | None = None


class SourceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    url: str | None
    source_type: str
    trust_tier: str
    trust_score: float
    fetch_method: str | None
    category: str | None
    description: str | None
    last_fetched_at: datetime | None
    fetch_frequency_hours: int | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
