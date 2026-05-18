"""Document schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class DocumentUploadResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    original_filename: str
    mime_type: str
    file_size: int
    processing_status: str
    created_at: datetime


class DocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    original_filename: str
    mime_type: str
    file_size: int
    checksum_sha256: str
    processing_status: str
    ocr_required: bool
    ocr_confidence: float | None
    parser_used: str | None
    page_count: int | None
    language: str | None
    document_type: str | None
    trust_tier: str
    antivirus_scanned: bool
    antivirus_clean: bool | None
    injection_scan_passed: bool | None
    source_url: str | None
    created_at: datetime
    processed_at: datetime | None


class DocumentListResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    original_filename: str
    mime_type: str
    file_size: int
    processing_status: str
    document_type: str | None
    trust_tier: str
    created_at: datetime


class DocumentSearchParams(BaseModel):
    query: str | None = None
    document_type: str | None = None
    trust_tier: str | None = None
    processing_status: str | None = None
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)


class ChunkResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    chunk_index: int
    content: str
    page_number: int | None
    section: str | None
    chunk_type: str
    confidence_score: float
    trust_score: float
