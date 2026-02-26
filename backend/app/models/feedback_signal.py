from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import FeedbackRating, TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.content_item import ContentItem


class FeedbackSignal(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "feedback_signals"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False)
    content_item_id: Mapped[str] = mapped_column(ForeignKey("content_items.id", ondelete="CASCADE"), nullable=False)
    human_rating: Mapped[FeedbackRating] = mapped_column(SAEnum(FeedbackRating), default=FeedbackRating.ok)
    rating_reason: Mapped[str | None] = mapped_column(nullable=True)
    platform_metrics: Mapped[dict] = mapped_column(JSON, default=dict)
    improvement_notes: Mapped[str | None] = mapped_column(nullable=True)

    content_item: Mapped["ContentItem"] = relationship(back_populates="feedback_signals")
