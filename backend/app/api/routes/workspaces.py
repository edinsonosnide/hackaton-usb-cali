from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_workspace_or_404, require_workspace_scope
from app.models.brand_profile import BrandProfile
from app.models.knowledge_item import KnowledgeItem
from app.models.workspace import Workspace
from app.schemas.knowledge import KnowledgeItemCreate, KnowledgeItemResponse
from app.schemas.workspace import BrandProfileResponse, BrandProfileUpsert, WorkspaceCreate, WorkspaceResponse

router = APIRouter(prefix="/workspaces", tags=["workspaces"])


@router.post("", response_model=WorkspaceResponse, status_code=201)
def create_workspace(payload: WorkspaceCreate, db: Session = Depends(get_db)):
    workspace = Workspace(
        name=payload.name,
        industry=payload.industry,
        timezone=payload.timezone,
        owner_name=payload.owner_name,
    )
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace


@router.get("/{workspace_id}", response_model=WorkspaceResponse, dependencies=[Depends(require_workspace_scope)])
def get_workspace(workspace_id: str, db: Session = Depends(get_db)):
    return get_workspace_or_404(workspace_id, db)


@router.get("", response_model=list[WorkspaceResponse])
def list_workspaces(db: Session = Depends(get_db)):
    query = select(Workspace).order_by(Workspace.created_at.desc())
    return list(db.scalars(query).all())


@router.put("/{workspace_id}/brand-profile", response_model=BrandProfileResponse, dependencies=[Depends(require_workspace_scope)])
def upsert_brand_profile(workspace_id: str, payload: BrandProfileUpsert, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)

    profile = db.scalar(select(BrandProfile).where(BrandProfile.workspace_id == workspace_id))
    if profile is None:
        profile = BrandProfile(workspace_id=workspace_id)
        db.add(profile)

    profile.brand_voice = payload.brand_voice
    profile.target_audience = payload.target_audience
    profile.value_proposition = payload.value_proposition
    profile.dos = payload.dos
    profile.donts = payload.donts
    profile.compliance_rules = payload.compliance_rules

    db.commit()
    db.refresh(profile)
    return profile


@router.post("/{workspace_id}/knowledge-items", response_model=KnowledgeItemResponse, status_code=201, dependencies=[Depends(require_workspace_scope)])
def create_knowledge_item(workspace_id: str, payload: KnowledgeItemCreate, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)

    knowledge = KnowledgeItem(
        workspace_id=workspace_id,
        type=payload.type,
        title=payload.title,
        content=payload.content,
        source=payload.source,
    )
    db.add(knowledge)
    db.commit()
    db.refresh(knowledge)
    return knowledge


@router.get("/{workspace_id}/knowledge-items", response_model=list[KnowledgeItemResponse], dependencies=[Depends(require_workspace_scope)])
def list_knowledge_items(workspace_id: str, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)
    query = select(KnowledgeItem).where(KnowledgeItem.workspace_id == workspace_id).order_by(KnowledgeItem.created_at.desc())
    return list(db.scalars(query).all())
