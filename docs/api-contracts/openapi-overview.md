# API Contracts Overview

## Base URL
```
/api/v1
```

## Authentication
All endpoints (except health) require JWT Bearer token.

## Endpoints

### Health
- `GET /health` — System health check

### Authentication
- `POST /auth/register` — Register new user
- `POST /auth/login` — Login and get tokens
- `POST /auth/refresh` — Refresh access token
- `GET /auth/me` — Get current user profile

### Projects
- `GET /projects` — List projects (filterable by state, district, ministry, scheme, sector, status)
- `GET /projects/stats` — Aggregated project statistics
- `GET /projects/{id}` — Get project details with budgets, milestones, tenders
- `POST /projects` — Create project (admin only)
- `PATCH /projects/{id}` — Update project (admin only)

### Documents
- `POST /documents/upload` — Upload document (security gateway applied)
- `GET /documents` — List documents (filterable)
- `GET /documents/{id}` — Get document details
- `GET /documents/{id}/chunks` — Get document chunks

### Sources
- `GET /sources` — List registered sources
- `GET /sources/{id}` — Get source details
- `POST /sources` — Register new source (admin only)
- `PATCH /sources/{id}` — Update source (admin only)

### Query
- `POST /query` — Evidence-grounded RAG query
- `POST /query/search` — Hybrid document search

## Response Format
All responses use JSON (orjson serialization).
Error responses follow:
```json
{
  "detail": "Error description"
}
```

## Rate Limits
- 60 requests/minute per IP
- 1000 requests/hour per IP
- Configurable per user role
