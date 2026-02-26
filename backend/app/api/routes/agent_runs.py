from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_content_item_or_404, get_db, get_workspace_or_404, require_workspace_scope
from app.models.agent_run import AgentRun
from app.schemas.agent import AgentRunResponse

router = APIRouter(prefix="/workspaces/{workspace_id}", tags=["agent-runs"], dependencies=[Depends(require_workspace_scope)])


@router.get("/content-items/{item_id}/agent-runs", response_model=list[AgentRunResponse])
def list_agent_runs(workspace_id: str, item_id: str, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)
    get_content_item_or_404(workspace_id, item_id, db)

    query = (
        select(AgentRun)
        .where(AgentRun.workspace_id == workspace_id, AgentRun.content_item_id == item_id)
        .order_by(AgentRun.started_at.asc())
    )
    return list(db.scalars(query).all())
