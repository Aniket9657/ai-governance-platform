"""Embedding generation and vector indexing service.

Handles:
- Text chunking with source boundaries preserved
- Embedding generation using SentenceTransformers
- Vector storage in Qdrant
- Lexical indexing in Elasticsearch
- Metadata attachment for filtering
"""

from dataclasses import dataclass, field


@dataclass
class TextChunk:
    content: str
    document_id: str
    chunk_index: int
    page_number: int | None = None
    section: str | None = None
    source_id: str | None = None
    trust_tier: str = "low"
    trust_score: float = 0.3
    metadata: dict = field(default_factory=dict)


@dataclass
class EmbeddingConfig:
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    chunk_size: int = 512
    chunk_overlap: int = 50
    batch_size: int = 32
    collection_name: str = "governance_docs"


def chunk_text(
    text: str,
    document_id: str,
    chunk_size: int = 512,
    chunk_overlap: int = 50,
    page_number: int | None = None,
) -> list[TextChunk]:
    """Split text into overlapping chunks while preserving source boundaries."""
    chunks: list[TextChunk] = []
    words = text.split()

    start = 0
    chunk_index = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk_content = " ".join(words[start:end])

        if chunk_content.strip():
            chunks.append(
                TextChunk(
                    content=chunk_content,
                    document_id=document_id,
                    chunk_index=chunk_index,
                    page_number=page_number,
                )
            )
            chunk_index += 1

        start += chunk_size - chunk_overlap
        if start >= len(words):
            break

    return chunks
