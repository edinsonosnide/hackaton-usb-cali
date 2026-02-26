from typing import TYPE_CHECKING

from sqlalchemy import DateTime
from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, JSON, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import AgentRunStatus, UUIDMixin

if TYPE_CHECKING:
    from app.models.content_item import ContentItem


class AgentRun(UUIDMixin, Base):
    __tablename__ = "agent_runs"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False)
    content_item_id: Mapped[str] = mapped_column(ForeignKey("content_items.id", ondelete="CASCADE"), nullable=False)
    agent_name: Mapped[str] = mapped_column(String(120), nullable=False)
    input_snapshot: Mapped[dict] = mapped_column(JSON, default=dict)
    output_snapshot: Mapped[dict] = mapped_column(JSON, default=dict)
    reasoning_summary: Mapped[str | None] = mapped_column(nullable=True)
    started_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    finished_at: Mapped[str | None] = mapped_column(DateTime(timezone=True), nullable=True)
    status: Mapped[AgentRunStatus] = mapped_column(SAEnum(AgentRunStatus), default=AgentRunStatus.success)

    content_item: Mapped["ContentItem"] = relationship(back_populates="agent_runs")
