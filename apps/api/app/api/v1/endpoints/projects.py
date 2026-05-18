"""Project management endpoints."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, require_admin
from app.models.project import Project
from app.models.user import User
from app.schemas.project import (
    ProjectCreate,
    ProjectListResponse,
    ProjectResponse,
    ProjectUpdate,
)

router = APIRouter()


@router.get("", response_model=list[ProjectListResponse])
async def list_projects(
    state: str | None = None,
    district: str | None = None,
    ministry: str | None = None,
    scheme: str | None = None,
    sector: str | None = None,
    project_status: str | None = Query(None, alias="status"),
    verified_only: bool = False,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> list[Project]:
    query = select(Project)

    if state:
        query = query.where(Project.state == state)
    if district:
        query = query.where(Project.district == district)
    if ministry:
        query = query.where(Project.ministry == ministry)
    if scheme:
        query = query.where(Project.scheme == scheme)
    if sector:
        query = query.where(Project.sector == sector)
    if project_status:
        query = query.where(Project.status == project_status)
    if verified_only:
        query = query.where(Project.verified.is_(True))

    query = query.order_by(Project.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("/stats")
async def project_stats(
    db: AsyncSession = Depends(get_db),
) -> dict:
    total = await db.execute(select(func.count(Project.id)))
    by_status = await db.execute(
        select(Project.status, func.count(Project.id)).group_by(Project.status)
    )
    by_state = await db.execute(
        select(Project.state, func.count(Project.id))
        .where(Project.state.isnot(None))
        .group_by(Project.state)
        .order_by(func.count(Project.id).desc())
        .limit(20)
    )

    return {
        "total_projects": total.scalar_one(),
        "by_status": dict(by_status.all()),
        "top_states": dict(by_state.all()),
    }


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    project_id: str,
    db: AsyncSession = Depends(get_db),
) -> Project:
    result = await db.execute(select(Project).where(Project.id == project_id))
    project = result.scalar_one_or_none()
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    return project


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    request: ProjectCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin),
) -> Project:
    project = Project(**request.model_dump())
    db.add(project)
    await db.flush()
    await db.refresh(project)
    return project


@router.patch("/{project_id}", response_model=ProjectResponse)
async def update_project(
    project_id: str,
    request: ProjectUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin),
) -> Project:
    result = await db.execute(select(Project).where(Project.id == project_id))
    project = result.scalar_one_or_none()
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    update_data = request.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(project, field, value)

    project.version += 1
    await db.flush()
    await db.refresh(project)
    return project
