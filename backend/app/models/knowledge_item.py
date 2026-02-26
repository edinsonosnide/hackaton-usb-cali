from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import KnowledgeType, TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.workspace import Workspace


class KnowledgeItem(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "knowledge_items"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False)
    type: Mapped[KnowledgeType] = mapped_column(SAEnum(KnowledgeType), default=KnowledgeType.note)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(nullable=False)
    source: Mapped[str | None] = mapped_column(String(500), nullable=True)

    workspace: Mapped["Workspace"] = relationship(back_populates="knowledge_items")
