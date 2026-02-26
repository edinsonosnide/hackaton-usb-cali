from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import BriefStatus, TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.content_plan import ContentPlan
    from app.models.workspace import Workspace


class CampaignBrief(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "campaign_briefs"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    goal: Mapped[str] = mapped_column(String(500), nullable=False)
    audience: Mapped[str] = mapped_column(nullable=False)
    offer: Mapped[str] = mapped_column(nullable=False)
    tone: Mapped[str] = mapped_column(String(120), nullable=False)
    cta: Mapped[str] = mapped_column(String(255), nullable=False)
    constraints: Mapped[dict] = mapped_column(JSON, default=dict)
    status: Mapped[BriefStatus] = mapped_column(SAEnum(BriefStatus), default=BriefStatus.active)

    workspace: Mapped["Workspace"] = relationship(back_populates="campaign_briefs")
    content_plans: Mapped[list["ContentPlan"]] = relationship(back_populates="campaign_brief", cascade="all, delete-orphan")
