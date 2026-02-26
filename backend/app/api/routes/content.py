from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.api.deps import (
    get_content_item_or_404,
    get_content_plan_or_404,
    get_db,
    get_workspace_or_404,
    require_workspace_scope,
)
from app.models.campaign_brief import CampaignBrief
from app.models.common import ContentStatus
from app.models.content_plan import ContentPlan
from app.schemas.campaign import ContentPlanCreate, ContentPlanResponse, ContentPlanWithItemsResponse
from app.schemas.common import WorkflowRunResponse
from app.schemas.content import ContentItemPatch, ContentItemResponse, ContentRejectRequest
from app.services.orchestrator import run_initial_workflow

router = APIRouter(prefix="/workspaces/{workspace_id}", tags=["content"], dependencies=[Depends(require_workspace_scope)])


@router.post("/content-plans", response_model=WorkflowRunResponse, status_code=202)
def create_content_plan(workspace_id: str, payload: ContentPlanCreate, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)

    brief = db.scalar(
        select(CampaignBrief).where(
            CampaignBrief.id == payload.campaign_brief_id,
            CampaignBrief.workspace_id == workspace_id,
        )
    )
    if brief is None:
        raise HTTPException(status_code=404, detail="Campaign brief not found")

    plan = ContentPlan(
        workspace_id=workspace_id,
        campaign_brief_id=payload.campaign_brief_id,
        week_start=payload.week_start,
    )
    db.add(plan)
    db.flush()

    result = run_initial_workflow(
        db,
        workspace_id=workspace_id,
        content_plan=plan,
        targets=payload.targets,
        execution_mode=payload.execution_mode,
    )

    db.commit()

    return WorkflowRunResponse(
        content_plan_id=result.content_plan_id,
        status=result.status,
        workflow_run_id=result.workflow_run_id,
    )


@router.get("/content-plans", response_model=list[ContentPlanResponse])
def list_content_plans(workspace_id: str, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)
    query = (
        select(ContentPlan)
        .where(ContentPlan.workspace_id == workspace_id)
        .order_by(ContentPlan.created_at.desc())
    )
    return list(db.scalars(query).all())


@router.get("/content-plans/{plan_id}", response_model=ContentPlanWithItemsResponse)
def get_content_plan(workspace_id: str, plan_id: str, db: Session = Depends(get_db)):
    plan = db.scalar(
        select(ContentPlan)
        .where(ContentPlan.id == plan_id, ContentPlan.workspace_id == workspace_id)
        .options(selectinload(ContentPlan.content_items))
    )
    if plan is None:
        raise HTTPException(status_code=404, detail="Content plan not found")
    return plan


@router.get("/content-items/{item_id}", response_model=ContentItemResponse)
def get_content_item(workspace_id: str, item_id: str, db: Session = Depends(get_db)):
    return get_content_item_or_404(workspace_id, item_id, db)


@router.patch("/content-items/{item_id}", response_model=ContentItemResponse)
def patch_content_item(workspace_id: str, item_id: str, payload: ContentItemPatch, db: Session = Depends(get_db)):
    item = get_content_item_or_404(workspace_id, item_id, db)

    updates = payload.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)
    return item


@router.post("/content-items/{item_id}/submit-review", response_model=ContentItemResponse)
def submit_content_item_for_review(workspace_id: str, item_id: str, db: Session = Depends(get_db)):
    item = get_content_item_or_404(workspace_id, item_id, db)
    if item.status not in {ContentStatus.draft, ContentStatus.rejected}:
        raise HTTPException(status_code=409, detail="Item cannot move to in_review from current state")

    has_agent_outputs = len(item.agent_runs) > 0
    if not has_agent_outputs:
        raise HTTPException(status_code=409, detail="Item requires agent outputs before review")

    item.status = ContentStatus.in_review
    db.commit()
    db.refresh(item)
    return item


@router.post("/content-items/{item_id}/approve", response_model=ContentItemResponse)
def approve_content_item(workspace_id: str, item_id: str, db: Session = Depends(get_db)):
    item = get_content_item_or_404(workspace_id, item_id, db)
    if item.status != ContentStatus.in_review:
        raise HTTPException(status_code=409, detail="Item can only be approved from in_review")

    item.status = ContentStatus.approved
    db.commit()
    db.refresh(item)
    return item


@router.post("/content-items/{item_id}/reject", response_model=ContentItemResponse)
def reject_content_item(workspace_id: str, item_id: str, payload: ContentRejectRequest, db: Session = Depends(get_db)):
    item = get_content_item_or_404(workspace_id, item_id, db)
    if item.status != ContentStatus.in_review:
        raise HTTPException(status_code=409, detail="Item can only be rejected from in_review")

    item.status = ContentStatus.rejected

    storyboard = item.storyboard or {}
    storyboard["rejection_reason"] = payload.reason
    storyboard["rejected_at"] = datetime.utcnow().isoformat()
    item.storyboard = storyboard

    db.commit()
    db.refresh(item)
    return item
