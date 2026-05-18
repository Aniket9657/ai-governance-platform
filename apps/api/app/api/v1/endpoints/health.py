"""Health check endpoints."""

from fastapi import APIRouter

from app.core.config import settings
from app.schemas.query import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        services={
            "api": "running",
            "database": "configured",
            "redis": "configured",
            "qdrant": "configured",
            "elasticsearch": "configured",
            "neo4j": "configured",
        },
    )
