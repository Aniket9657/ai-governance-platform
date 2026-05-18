# AI Governance Intelligence Platform (India)

A production-grade civic intelligence system for tracking Indian government projects, public spending, infrastructure execution, and administrative hierarchy with evidence-grounded, citation-backed answers.

## Architecture

```
ai-governance-platform/
├── apps/
│   ├── web/          # Next.js 15 frontend (App Router)
│   ├── api/          # FastAPI backend
│   └── worker/       # Background workers (ingestion, OCR, embedding)
├── packages/
│   ├── ui/           # Shared UI components
│   ├── types/        # Shared TypeScript types
│   ├── config/       # Shared configuration
│   ├── prompts/      # Guarded prompt templates
│   └── schemas/      # Shared JSON/OpenAPI schemas
├── infrastructure/
│   ├── docker/       # Docker configurations
│   ├── k8s/          # Kubernetes manifests
│   ├── github-actions/ # CI/CD pipelines
│   └── monitoring/   # Prometheus, Grafana configs
└── docs/
    ├── architecture/
    ├── security/
    ├── data-governance/
    ├── trust-policy/
    └── api-contracts/
```

## Technology Stack

### Frontend
- **Next.js 15** with App Router
- **TypeScript** (strict mode)
- **Tailwind CSS** + **shadcn/ui**
- **Recharts** for dashboard charts
- **Leaflet** for maps

### Backend
- **Python 3.12** + **FastAPI**
- **Pydantic v2** for validation
- **SQLAlchemy 2.x** with async support
- **Alembic** for migrations

### Databases & Services
- **PostgreSQL** — primary system of record
- **Neo4j** — knowledge graph
- **Qdrant** — vector database
- **Elasticsearch** — lexical search
- **Redis** — caching, queues, rate limiting
- **MinIO** — S3-compatible object storage

### AI / NLP
- **LlamaIndex** — primary RAG pipeline
- **Hugging Face Transformers** + **SentenceTransformers**
- **spaCy** — NLP processing

### Document Processing
- **PyMuPDF**, **pdfplumber** — PDF parsing
- **Tesseract OCR**, **PaddleOCR** — OCR engines
- **Unstructured** — document parsing

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+
- Python 3.12+

### Development Setup

```bash
# Clone the repository
git clone https://github.com/Aniket9657/ai-governance-platform.git
cd ai-governance-platform

# Start infrastructure services
docker compose up -d

# Backend setup
cd apps/api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000

# Frontend setup (in another terminal)
cd apps/web
npm install
npm run dev
```

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

## Core Modules

1. **Source Registry** — Tracks trusted data sources with provenance
2. **Ingestion Pipeline** — Scheduled/manual data ingestion with deduplication
3. **Document Security Gateway** — MIME verification, ClamAV scanning, sandboxed parsing
4. **OCR & Parsing Engine** — Tiered extraction with confidence scoring
5. **Structured Extraction** — Entity extraction with full provenance
6. **Canonical Data Store** — Versioned PostgreSQL records
7. **Knowledge Graph** — Neo4j-backed entity relationships
8. **Embedding & Retrieval** — Hybrid search (BM25 + vector)
9. **Evidence Validation** — Cross-source corroboration
10. **Query & Reasoning** — RAG-based answer generation
11. **Public Interface** — Search, dashboards, document explorer
12. **Admin Console** — Review, approve, resolve conflicts
13. **Audit Trail** — Immutable event logging
14. **Security Monitoring** — Auth events, abuse detection

## Trust Tiers

| Tier | Sources |
|------|---------|
| **HIGH** | CAG reports, ministry notifications, official gazettes, parliament records |
| **MEDIUM** | RTI responses, district notices, tender addenda |
| **LOW** | User uploads, unofficial compilations, OCR without corroboration |

## License

Private — All rights reserved.
