"""Source Registry model for tracking trusted data sources."""

import uuid
from datetime import UTC, datetime

from sqlalchemy import DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Source(Base):
    __tablename__ = "sources"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    name: Mapped[str] = mapped_column(String(500), nullable=False, index=True)
    url: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_type: Mapped[str] = mapped_column(
        String(100), nullable=False, index=True
    )  # portal, api, upload, scrape
    trust_tier: Mapped[str] = mapped_column(
        String(20), nullable=False, default="low", index=True
    )  # high, medium, low
    trust_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.5)
    fetch_method: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )  # api, scrape, upload, manual
    category: Mapped[str | None] = mapped_column(
        String(200), nullable=True
    )  # cag, rti, gazette, ministry, etc.
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    last_fetched_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    fetch_frequency_hours: Mapped[int | None] = mapped_column(Integer, nullable=True)
    checksum: Mapped[str | None] = mapped_column(String(128), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )
