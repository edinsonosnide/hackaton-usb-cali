from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_workspace_or_404, require_workspace_scope
from app.models.campaign_brief import CampaignBrief
from app.schemas.campaign import CampaignBriefCreate, CampaignBriefResponse

router = APIRouter(
    prefix="/workspaces/{workspace_id}/campaign-briefs",
    tags=["campaign-briefs"],
    dependencies=[Depends(require_workspace_scope)],
)


@router.post("", response_model=CampaignBriefResponse, status_code=201)
def create_campaign_brief(workspace_id: str, payload: CampaignBriefCreate, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)

    brief = CampaignBrief(
        workspace_id=workspace_id,
        title=payload.title,
        goal=payload.goal,
        audience=payload.audience,
        offer=payload.offer,
        tone=payload.tone,
        cta=payload.cta,
        constraints=payload.constraints,
        status=payload.status,
    )
    db.add(brief)
    db.commit()
    db.refresh(brief)
    return brief


@router.get("", response_model=list[CampaignBriefResponse])
def list_campaign_briefs(workspace_id: str, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)
    query = (
        select(CampaignBrief)
        .where(CampaignBrief.workspace_id == workspace_id)
        .order_by(CampaignBrief.created_at.desc())
    )
    return list(db.scalars(query).all())


@router.get("/{brief_id}", response_model=CampaignBriefResponse)
def get_campaign_brief(workspace_id: str, brief_id: str, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)

    brief = db.scalar(
        select(CampaignBrief).where(
            CampaignBrief.id == brief_id,
            CampaignBrief.workspace_id == workspace_id,
        )
    )
    if brief is None:
        raise HTTPException(status_code=404, detail="Campaign brief not found")

    return brief
