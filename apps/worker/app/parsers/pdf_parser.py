"""Tiered PDF parsing engine.

Selects parser based on document complexity and layout:
1. PyMuPDF (fast, good for text-heavy PDFs)
2. pdfplumber (good for tables and structured layouts)
3. Tesseract OCR (for scanned documents)
4. PaddleOCR (for complex scripts and layouts)
5. Unstructured (for mixed-layout documents)

Each parser reports confidence scores and extraction metadata.
"""

from dataclasses import dataclass, field
from enum import Enum


class ParserType(str, Enum):
    PYMUPDF = "pymupdf"
    PDFPLUMBER = "pdfplumber"
    TESSERACT = "tesseract"
    PADDLEOCR = "paddleocr"
    UNSTRUCTURED = "unstructured"


@dataclass
class ParsedPage:
    page_number: int
    text: str
    tables: list[list[list[str]]] = field(default_factory=list)
    confidence: float = 0.0
    parser_used: ParserType = ParserType.PYMUPDF
    has_images: bool = False
    language: str | None = None


@dataclass
class ParseResult:
    pages: list[ParsedPage]
    total_pages: int
    parser_used: ParserType
    average_confidence: float
    metadata: dict = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)


def select_parser(mime_type: str, file_size: int, has_text_layer: bool) -> ParserType:
    """Select the most appropriate parser based on document characteristics."""
    if not has_text_layer:
        if file_size > 10 * 1024 * 1024:
            return ParserType.PADDLEOCR
        return ParserType.TESSERACT

    if mime_type == "application/pdf":
        return ParserType.PYMUPDF

    return ParserType.UNSTRUCTURED
