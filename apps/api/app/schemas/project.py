"""Project-related schemas."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class ProjectBase(BaseModel):
    name: str = Field(..., max_length=1000)
    project_id: str | None = Field(None, max_length=200)
    scheme: str | None = Field(None, max_length=500)
    sector: str | None = Field(None, max_length=200)
    ministry: str | None = Field(None, max_length=500)
    department: str | None = Field(None, max_length=500)
    state: str | None = Field(None, max_length=200)
    district: str | None = Field(None, max_length=200)
    constituency: str | None = Field(None, max_length=200)
    status: str = Field("unknown", max_length=50)
    description: str | None = None


class ProjectCreate(ProjectBase):
    source_id: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    start_date: date | None = None
    expected_completion_date: date | None = None
    executing_agency: str | None = Field(None, max_length=500)


class ProjectUpdate(BaseModel):
    name: str | None = Field(None, max_length=1000)
    status: str | None = Field(None, max_length=50)
    completion_percentage: float | None = Field(None, ge=0, le=100)
    revised_completion_date: date | None = None
    actual_completion_date: date | None = None
    description: str | None = None
    verified: bool | None = None


class BudgetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    budget_type: str
    amount: float
    currency: str
    financial_year: str | None
    funding_source: str | None
    central_share: float | None
    state_share: float | None
    released_amount: float | None
    expenditure: float | None
    confidence_score: float
    verified: bool


class MilestoneResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    description: str | None
    target_date: date | None
    actual_date: date | None
    status: str
    completion_percentage: float | None


class TenderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    tender_id: str | None
    title: str
    tender_type: str | None
    estimated_value: float | None
    awarded_value: float | None
    currency: str
    publish_date: date | None
    closing_date: date | None
    award_date: date | None
    status: str
    confidence_score: float
    verified: bool


class ProjectResponse(ProjectBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    completion_percentage: float | None
    start_date: date | None
    expected_completion_date: date | None
    actual_completion_date: date | None
    revised_completion_date: date | None
    executing_agency: str | None
    latitude: float | None
    longitude: float | None
    geo_verified: bool
    confidence_score: float
    verified: bool
    version: int
    created_at: datetime
    updated_at: datetime
    budgets: list[BudgetResponse] = []
    milestones: list[MilestoneResponse] = []
    tenders: list[TenderResponse] = []


class ProjectListResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    project_id: str | None
    name: str
    scheme: str | None
    sector: str | None
    state: str | None
    district: str | None
    status: str
    completion_percentage: float | None
    confidence_score: float
    verified: bool
    created_at: datetime


class ProjectSearchParams(BaseModel):
    query: str | None = None
    state: str | None = None
    district: str | None = None
    ministry: str | None = None
    scheme: str | None = None
    sector: str | None = None
    status: str | None = None
    verified_only: bool = False
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)
