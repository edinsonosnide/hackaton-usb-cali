from typing import TYPE_CHECKING

from sqlalchemy import DateTime
from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import UUIDMixin, WorkflowRunStatus

if TYPE_CHECKING:
    from app.models.content_plan import ContentPlan


class WorkflowRun(UUIDMixin, Base):
    __tablename__ = "workflow_runs"

    content_plan_id: Mapped[str] = mapped_column(ForeignKey("content_plans.id", ondelete="CASCADE"), nullable=False)
    status: Mapped[WorkflowRunStatus] = mapped_column(SAEnum(WorkflowRunStatus), default=WorkflowRunStatus.queued)
    started_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    finished_at: Mapped[str | None] = mapped_column(DateTime(timezone=True), nullable=True)

    content_plan: Mapped["ContentPlan"] = relationship(back_populates="workflow_runs")
