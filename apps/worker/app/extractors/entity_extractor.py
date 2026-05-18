"""Structured entity extraction from document text.

Extracts and normalizes governance entities:
- Project name, ID, scheme
- Ministry, department
- State, district
- Contractor, tender ID
- Budget values, expenditure
- Dates, milestones
- Politicians (only when directly evidenced)
- Geo-coordinates (when verified)

Every extracted field stores:
- value
- confidence_score
- extractor_used
- source_file or URL
- page_number or section
- extraction_timestamp
- hash/reference_id
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass
class ExtractedField:
    field_name: str
    value: str
    confidence_score: float
    extractor_used: str
    source_file: str | None = None
    source_url: str | None = None
    page_number: int | None = None
    section: str | None = None
    extraction_timestamp: str = field(
        default_factory=lambda: datetime.now(UTC).isoformat()
    )
    reference_id: str | None = None


@dataclass
class ExtractionResult:
    document_id: str
    fields: list[ExtractedField] = field(default_factory=list)
    entities_found: int = 0
    confidence_average: float = 0.0
    warnings: list[str] = field(default_factory=list)


GOVERNANCE_ENTITY_TYPES = [
    "project_name",
    "project_id",
    "scheme",
    "ministry",
    "department",
    "state",
    "district",
    "contractor",
    "tender_id",
    "budget_original",
    "budget_revised",
    "expenditure",
    "date_start",
    "date_completion",
    "milestone",
    "geo_latitude",
    "geo_longitude",
]
