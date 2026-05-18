"""Query and answer schemas for the RAG pipeline."""

from pydantic import BaseModel, Field


class Citation(BaseModel):
    source_name: str
    source_url: str | None = None
    document_id: str | None = None
    page_number: int | None = None
    section: str | None = None
    trust_tier: str
    confidence_score: float = Field(ge=0.0, le=1.0)
    excerpt: str | None = None
    retrieval_timestamp: str | None = None


class ContradictionFlag(BaseModel):
    field: str
    source_a: str
    value_a: str
    source_b: str
    value_b: str
    description: str


class QueryRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=2000)
    filters: dict[str, str | list[str]] | None = None
    state: str | None = None
    district: str | None = None
    ministry: str | None = None
    date_from: str | None = None
    date_to: str | None = None
    trust_tier_min: str | None = None
    max_results: int = Field(10, ge=1, le=50)


class QueryResponse(BaseModel):
    query: str
    answer: str
    confidence: float = Field(ge=0.0, le=1.0)
    citations: list[Citation] = []
    contradictions: list[ContradictionFlag] = []
    retrieval_method: str
    evidence_count: int
    trust_context: str
    disclaimer: str | None = None


class HealthResponse(BaseModel):
    status: str
    version: str
    services: dict[str, str]
