"""Project, Budget, Contractor, Tender, and Milestone models."""

import uuid
from datetime import UTC, datetime
from datetime import date as date_type

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    project_id: Mapped[str | None] = mapped_column(
        String(200), unique=True, nullable=True, index=True
    )
    name: Mapped[str] = mapped_column(String(1000), nullable=False, index=True)
    scheme: Mapped[str | None] = mapped_column(String(500), nullable=True, index=True)
    sector: Mapped[str | None] = mapped_column(String(200), nullable=True, index=True)
    ministry: Mapped[str | None] = mapped_column(String(500), nullable=True, index=True)
    department: Mapped[str | None] = mapped_column(String(500), nullable=True, index=True)
    state: Mapped[str | None] = mapped_column(String(200), nullable=True, index=True)
    district: Mapped[str | None] = mapped_column(String(200), nullable=True, index=True)
    constituency: Mapped[str | None] = mapped_column(String(200), nullable=True)
    status: Mapped[str] = mapped_column(
        String(50), nullable=False, default="unknown", index=True
    )  # planned, in_progress, completed, delayed, stalled
    completion_percentage: Mapped[float | None] = mapped_column(Float, nullable=True)
    start_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    expected_completion_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    actual_completion_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    revised_completion_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    executing_agency: Mapped[str | None] = mapped_column(String(500), nullable=True)
    latitude: Mapped[float | None] = mapped_column(Float, nullable=True)
    longitude: Mapped[float | None] = mapped_column(Float, nullable=True)
    geo_verified: Mapped[bool] = mapped_column(default=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("sources.id"), nullable=True
    )
    confidence_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.5)
    extraction_method: Mapped[str | None] = mapped_column(String(100), nullable=True)
    verified: Mapped[bool] = mapped_column(default=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )

    budgets: Mapped[list["Budget"]] = relationship(back_populates="project", lazy="selectin")
    milestones: Mapped[list["Milestone"]] = relationship(back_populates="project", lazy="selectin")
    tenders: Mapped[list["Tender"]] = relationship(back_populates="project", lazy="selectin")


class Budget(Base):
    __tablename__ = "budgets"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id"), nullable=False, index=True
    )
    budget_type: Mapped[str] = mapped_column(
        String(100), nullable=False
    )  # original, revised, supplementary
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    currency: Mapped[str] = mapped_column(String(10), nullable=False, default="INR")
    financial_year: Mapped[str | None] = mapped_column(String(20), nullable=True)
    funding_source: Mapped[str | None] = mapped_column(String(500), nullable=True)
    central_share: Mapped[float | None] = mapped_column(Float, nullable=True)
    state_share: Mapped[float | None] = mapped_column(Float, nullable=True)
    released_amount: Mapped[float | None] = mapped_column(Float, nullable=True)
    expenditure: Mapped[float | None] = mapped_column(Float, nullable=True)
    source_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("sources.id"), nullable=True
    )
    source_page: Mapped[str | None] = mapped_column(String(50), nullable=True)
    confidence_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.5)
    verified: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    project: Mapped["Project"] = relationship(back_populates="budgets")


class Contractor(Base):
    __tablename__ = "contractors"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    name: Mapped[str] = mapped_column(String(500), nullable=False, index=True)
    registration_number: Mapped[str | None] = mapped_column(
        String(200), unique=True, nullable=True
    )
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    state: Mapped[str | None] = mapped_column(String(200), nullable=True)
    district: Mapped[str | None] = mapped_column(String(200), nullable=True)
    total_contracts: Mapped[int] = mapped_column(Integer, default=0)
    total_value: Mapped[float] = mapped_column(Float, default=0.0)
    source_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("sources.id"), nullable=True
    )
    confidence_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.5)
    verified: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )


class Tender(Base):
    __tablename__ = "tenders"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    tender_id: Mapped[str | None] = mapped_column(
        String(200), unique=True, nullable=True, index=True
    )
    project_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("projects.id"), nullable=True, index=True
    )
    contractor_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("contractors.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(1000), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    tender_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    estimated_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    awarded_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    currency: Mapped[str] = mapped_column(String(10), nullable=False, default="INR")
    publish_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    closing_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    award_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(
        String(50), nullable=False, default="published"
    )  # published, closed, awarded, cancelled
    procurement_portal: Mapped[str | None] = mapped_column(String(200), nullable=True)
    source_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("sources.id"), nullable=True
    )
    confidence_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.5)
    verified: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    project: Mapped["Project"] = relationship(back_populates="tenders")


class Milestone(Base):
    __tablename__ = "milestones"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    target_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    actual_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(
        String(50), nullable=False, default="pending"
    )  # pending, in_progress, completed, delayed
    completion_percentage: Mapped[float | None] = mapped_column(Float, nullable=True)
    source_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("sources.id"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    project: Mapped["Project"] = relationship(back_populates="milestones")
