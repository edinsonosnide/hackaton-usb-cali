from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import ContentStatus, ExecutionMode, PlatformTarget, TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.agent_run import AgentRun
    from app.models.content_plan import ContentPlan
    from app.models.export_package import ExportPackage
    from app.models.feedback_signal import FeedbackSignal


class ContentItem(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "content_items"

    content_plan_id: Mapped[str] = mapped_column(ForeignKey("content_plans.id", ondelete="CASCADE"), nullable=False)
    primary_angle: Mapped[str] = mapped_column(String(255), nullable=False)
    target_platform: Mapped[PlatformTarget] = mapped_column(SAEnum(PlatformTarget), default=PlatformTarget.ig_reel)
    execution_mode: Mapped[ExecutionMode] = mapped_column(SAEnum(ExecutionMode), default=ExecutionMode.human_production_guide)
    format_spec: Mapped[dict] = mapped_column(JSON, default=dict)
    caption_draft: Mapped[str | None] = mapped_column(nullable=True)
    storyboard: Mapped[dict] = mapped_column(JSON, default=dict)
    hashtags: Mapped[list[str]] = mapped_column(JSON, default=list)
    status: Mapped[ContentStatus] = mapped_column(SAEnum(ContentStatus), default=ContentStatus.draft)

    content_plan: Mapped["ContentPlan"] = relationship(back_populates="content_items")
    agent_runs: Mapped[list["AgentRun"]] = relationship(back_populates="content_item", cascade="all, delete-orphan")
    export_packages: Mapped[list["ExportPackage"]] = relationship(back_populates="content_item", cascade="all, delete-orphan")
    feedback_signals: Mapped[list["FeedbackSignal"]] = relationship(back_populates="content_item", cascade="all, delete-orphan")
