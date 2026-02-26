from fastapi import Header, HTTPException
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.content_item import ContentItem
from app.models.content_plan import ContentPlan
from app.models.workspace import Workspace


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_workspace_or_404(workspace_id: str, db: Session) -> Workspace:
    workspace = db.get(Workspace, workspace_id)
    if workspace is None:
        raise HTTPException(status_code=404, detail="Workspace not found")
    return workspace


def require_workspace_scope(
    workspace_id: str,
    x_workspace_id: str | None = Header(None, alias="X-Workspace-Id"),
):
    if not x_workspace_id:
        raise HTTPException(status_code=401, detail="Missing X-Workspace-Id header")
    if x_workspace_id != workspace_id:
        raise HTTPException(status_code=403, detail="Workspace scope mismatch")


def get_content_plan_or_404(workspace_id: str, plan_id: str, db: Session) -> ContentPlan:
    plan = db.get(ContentPlan, plan_id)
    if plan is None or plan.workspace_id != workspace_id:
        raise HTTPException(status_code=404, detail="Content plan not found")
    return plan


def get_content_item_or_404(workspace_id: str, item_id: str, db: Session) -> ContentItem:
    item = db.get(ContentItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Content item not found")

    if item.content_plan.workspace_id != workspace_id:
        raise HTTPException(status_code=404, detail="Content item not found in workspace")

    return item
