# System Architecture Overview

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Public Interface                        │
│  Next.js 15 (App Router) + Tailwind + shadcn/ui + Recharts     │
└─────────────────────┬───────────────────────────────────────────┘
                      │ HTTPS / API Gateway
┌─────────────────────▼───────────────────────────────────────────┐
│                      FastAPI Backend                            │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────────┐   │
│  │ Auth API │ │ Project  │ │ Document │ │ Query/RAG Engine │   │
│  │ (JWT)    │ │ API      │ │ API      │ │ (LlamaIndex)     │   │
│  └──────────┘ └──────────┘ └──────────┘ └──────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              Security Layer                               │   │
│  │  Rate Limiter · Input Sanitizer · RBAC · Audit Logger     │   │
│  └──────────────────────────────────────────────────────────┘   │
└───┬──────────┬──────────┬──────────┬──────────┬────────────────┘
    │          │          │          │          │
┌───▼──┐  ┌───▼──┐  ┌───▼──┐  ┌───▼──┐  ┌───▼────┐
│Postgr│  │Redis │  │Neo4j │  │Qdrant│  │Elastic │
│SQL   │  │      │  │      │  │      │  │search  │
└──────┘  └──────┘  └──────┘  └──────┘  └────────┘
    │
┌───▼──────────────────────────────────────────────────────────┐
│                    Worker Services                            │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌──────────┐  │
│  │ Ingestion  │ │ OCR/Parse  │ │ Embedding  │ │ Graph    │  │
│  │ Pipeline   │ │ Engine     │ │ Generator  │ │ Updater  │  │
│  └────────────┘ └────────────┘ └────────────┘ └──────────┘  │
└──────────────────────────────────────────────────────────────┘
    │
┌───▼──────────────────────────────────────────────────────────┐
│                    External Sources                           │
│  PAIMANA · PM Gati Shakti · GeM · CPPP · PIB · CAG · RTI    │
└──────────────────────────────────────────────────────────────┘
```

## Data Flow

1. **Ingestion**: Data enters via official APIs, browser scraping, or file uploads
2. **Security Gateway**: All inputs validated (MIME, signature, AV scan, injection check)
3. **Processing**: OCR, parsing, entity extraction with confidence scoring
4. **Storage**: Normalized entities in PostgreSQL, relationships in Neo4j
5. **Indexing**: Chunks embedded in Qdrant, lexically indexed in Elasticsearch
6. **Retrieval**: Hybrid search (BM25 + vector) with trust-weighted results
7. **Answer Generation**: RAG pipeline produces cited, confidence-scored answers
8. **Audit**: Every action logged immutably for governance compliance

## Module Responsibilities

| Module | Primary Store | Purpose |
|--------|--------------|---------|
| Source Registry | PostgreSQL | Track trusted data sources |
| Document Store | PostgreSQL + S3 | Document metadata + file storage |
| Knowledge Graph | Neo4j | Entity relationships |
| Vector Index | Qdrant | Semantic search |
| Lexical Index | Elasticsearch | Keyword/BM25 search |
| Cache Layer | Redis | Rate limiting, caching |
| Audit Trail | PostgreSQL | Immutable event log |

## Security Layers

1. **Input**: Schema validation, MIME check, AV scan, injection detection
2. **Application**: JWT auth, RBAC, rate limiting, CSP headers
3. **Database**: Parameterized queries, encrypted connections
4. **Vector**: Signed source metadata, trust scoring, poisoning detection
5. **Frontend**: DOMPurify sanitization, strict CSP, no raw HTML
