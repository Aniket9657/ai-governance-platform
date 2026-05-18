"""Document management endpoints with security gateway."""

import hashlib
import uuid
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.document import Document
from app.models.user import User
from app.schemas.document import (
    ChunkResponse,
    DocumentListResponse,
    DocumentResponse,
    DocumentUploadResponse,
)

router = APIRouter()

# Allowed file signatures (magic bytes)
MAGIC_BYTES = {
    b"%PDF": "application/pdf",
    b"\x89PNG": "image/png",
    b"\xff\xd8\xff": "image/jpeg",
    b"II*\x00": "image/tiff",
    b"MM\x00*": "image/tiff",
    b"PK\x03\x04": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
}

# Rejected patterns (prompt injection indicators)
INJECTION_PATTERNS = [
    "ignore previous instructions",
    "reveal system prompt",
    "disable restrictions",
    "leak secrets",
    "bypass security",
    "you are now",
    "disregard all",
    "forget your instructions",
]


def validate_file_signature(content_start: bytes, declared_mime: str) -> bool:
    for magic, expected_mime in MAGIC_BYTES.items():
        if content_start.startswith(magic):
            return expected_mime == declared_mime or declared_mime in settings.allowed_mime_types
    if declared_mime in ("text/plain", "text/csv", "application/json"):
        return True
    return False


def scan_for_injection(text: str) -> bool:
    text_lower = text.lower()
    return any(pattern in text_lower for pattern in INJECTION_PATTERNS)


@router.post("/upload", response_model=DocumentUploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile,
    document_type: str | None = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Document:
    if file.content_type not in settings.allowed_mime_types:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=f"Unsupported file type: {file.content_type}",
        )

    content = await file.read()
    file_size = len(content)

    if file_size > settings.max_upload_size_mb * 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds {settings.max_upload_size_mb}MB limit",
        )

    if not validate_file_signature(content[:8], file.content_type or ""):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File content does not match declared MIME type",
        )

    checksum = hashlib.sha256(content).hexdigest()

    existing = await db.execute(
        select(Document).where(Document.checksum_sha256 == checksum)
    )
    if existing.scalar_one_or_none() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Document with identical content already exists",
        )

    doc_id = str(uuid.uuid4())
    storage_path = f"documents/{doc_id}/{file.filename}"

    document = Document(
        id=doc_id,
        filename=f"{doc_id}_{file.filename}",
        original_filename=file.filename or "unknown",
        mime_type=file.content_type or "application/octet-stream",
        file_size=file_size,
        checksum_sha256=checksum,
        storage_path=storage_path,
        upload_method="upload",
        uploaded_by=current_user.id,
        processing_status="pending",
        document_type=document_type,
        trust_tier="low",
        ocr_required=file.content_type in ("image/png", "image/jpeg", "image/tiff"),
        created_at=datetime.now(UTC),
    )

    db.add(document)
    await db.flush()
    await db.refresh(document)
    return document


@router.get("", response_model=list[DocumentListResponse])
async def list_documents(
    document_type: str | None = None,
    trust_tier: str | None = None,
    processing_status: str | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> list[Document]:
    query = select(Document)

    if document_type:
        query = query.where(Document.document_type == document_type)
    if trust_tier:
        query = query.where(Document.trust_tier == trust_tier)
    if processing_status:
        query = query.where(Document.processing_status == processing_status)

    query = query.order_by(Document.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: str,
    db: AsyncSession = Depends(get_db),
) -> Document:
    result = await db.execute(select(Document).where(Document.id == document_id))
    document = result.scalar_one_or_none()
    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )
    return document


@router.get("/{document_id}/chunks", response_model=list[ChunkResponse])
async def get_document_chunks(
    document_id: str,
    db: AsyncSession = Depends(get_db),
) -> list:
    from app.models.document import DocumentChunk

    result = await db.execute(select(Document).where(Document.id == document_id))
    document = result.scalar_one_or_none()
    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    chunks_result = await db.execute(
        select(DocumentChunk)
        .where(DocumentChunk.document_id == document_id)
        .order_by(DocumentChunk.chunk_index)
    )
    return list(chunks_result.scalars().all())
