from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_content_item_or_404, get_db, get_workspace_or_404, require_workspace_scope
from app.models.content_item import ContentItem
from app.models.feedback_signal import FeedbackSignal
from app.models.knowledge_item import KnowledgeItem
from app.models.common import KnowledgeType
from app.schemas.feedback import (
    FeedbackCreate,
    FeedbackResponse,
    WeeklyOptimizationRequest,
    WeeklyOptimizationResponse,
)
from app.services.feedback_loop import (
    build_weekly_optimization,
    default_week_window,
    serialize_optimization_note,
    to_utc_window,
)

router = APIRouter(prefix="/workspaces/{workspace_id}", tags=["feedback"], dependencies=[Depends(require_workspace_scope)])


@router.post("/content-items/{item_id}/feedback", response_model=FeedbackResponse, status_code=201)
def create_feedback(workspace_id: str, item_id: str, payload: FeedbackCreate, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)
    get_content_item_or_404(workspace_id, item_id, db)

    feedback = FeedbackSignal(
        workspace_id=workspace_id,
        content_item_id=item_id,
        human_rating=payload.human_rating,
        rating_reason=payload.rating_reason,
        platform_metrics=payload.platform_metrics,
        improvement_notes=payload.improvement_notes,
    )
    db.add(feedback)
    db.commit()
    db.refresh(feedback)
    return feedback


@router.post("/feedback/weekly-optimization", response_model=WeeklyOptimizationResponse, status_code=201)
def build_weekly_feedback_optimization(
    workspace_id: str,
    payload: WeeklyOptimizationRequest,
    db: Session = Depends(get_db),
):
    get_workspace_or_404(workspace_id, db)

    week_start, week_end = payload.week_start, payload.week_end
    if week_start is None or week_end is None:
        default_start, default_end = default_week_window()
        week_start = week_start or default_start
        week_end = week_end or default_end

    if week_end < week_start:
        raise HTTPException(status_code=422, detail="week_end must be on or after week_start")

    start_dt, end_exclusive = to_utc_window(week_start, week_end)
    rows = db.execute(
        select(
            FeedbackSignal.human_rating,
            FeedbackSignal.rating_reason,
            FeedbackSignal.platform_metrics,
            FeedbackSignal.improvement_notes,
            ContentItem.target_platform,
        )
        .join(ContentItem, ContentItem.id == FeedbackSignal.content_item_id)
        .where(
            FeedbackSignal.workspace_id == workspace_id,
            FeedbackSignal.created_at >= start_dt,
            FeedbackSignal.created_at < end_exclusive,
        )
    ).all()

    feedback_rows = [
        {
            "human_rating": row.human_rating,
            "rating_reason": row.rating_reason,
            "platform_metrics": row.platform_metrics or {},
            "improvement_notes": row.improvement_notes,
            "target_platform": row.target_platform,
        }
        for row in rows
    ]

    if len(feedback_rows) < payload.min_feedback_items:
        raise HTTPException(
            status_code=422,
            detail=f"At least {payload.min_feedback_items} feedback items required for weekly optimization",
        )

    optimization = build_weekly_optimization(feedback_rows)
    note = serialize_optimization_note(optimization)

    knowledge = KnowledgeItem(
        workspace_id=workspace_id,
        type=KnowledgeType.note,
        title=f"Weekly optimization {week_start.isoformat()} to {week_end.isoformat()}",
        content=note,
        source="feedback_loop_v1",
    )
    db.add(knowledge)
    db.commit()
    db.refresh(knowledge)

    return WeeklyOptimizationResponse(
        week_start=week_start,
        week_end=week_end,
        feedback_count=optimization["window"]["feedback_count"],
        rating_distribution=optimization["rating_distribution"],
        platform_distribution=optimization["platform_distribution"],
        metric_averages=optimization["metric_averages"],
        recommendations=optimization["recommendations"],
        knowledge_item_id=knowledge.id,
    )
