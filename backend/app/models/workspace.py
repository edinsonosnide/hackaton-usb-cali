from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.brand_profile import BrandProfile
    from app.models.campaign_brief import CampaignBrief
    from app.models.content_plan import ContentPlan
    from app.models.knowledge_item import KnowledgeItem


class Workspace(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "workspaces"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    owner_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    industry: Mapped[str | None] = mapped_column(String(120), nullable=True)
    timezone: Mapped[str] = mapped_column(String(80), nullable=False, default="UTC")

    brand_profile: Mapped["BrandProfile"] = relationship(back_populates="workspace", uselist=False, cascade="all, delete-orphan")
    knowledge_items: Mapped[list["KnowledgeItem"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    campaign_briefs: Mapped[list["CampaignBrief"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    content_plans: Mapped[list["ContentPlan"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
