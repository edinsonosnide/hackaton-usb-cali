from typing import TYPE_CHECKING

from sqlalchemy import Date
from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import PlanStatus, TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.campaign_brief import CampaignBrief
    from app.models.content_item import ContentItem
    from app.models.workflow_run import WorkflowRun
    from app.models.workspace import Workspace


class ContentPlan(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "content_plans"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False)
    campaign_brief_id: Mapped[str] = mapped_column(ForeignKey("campaign_briefs.id", ondelete="CASCADE"), nullable=False)
    week_start: Mapped[str] = mapped_column(Date, nullable=False)
    status: Mapped[PlanStatus] = mapped_column(SAEnum(PlanStatus), default=PlanStatus.draft)

    workspace: Mapped["Workspace"] = relationship(back_populates="content_plans")
    campaign_brief: Mapped["CampaignBrief"] = relationship(back_populates="content_plans")
    content_items: Mapped[list["ContentItem"]] = relationship(back_populates="content_plan", cascade="all, delete-orphan")
    workflow_runs: Mapped[list["WorkflowRun"]] = relationship(back_populates="content_plan", cascade="all, delete-orphan")
