from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import UUIDMixin

if TYPE_CHECKING:
    from app.models.workspace import Workspace


class BrandProfile(UUIDMixin, Base):
    __tablename__ = "brand_profiles"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), unique=True, nullable=False)
    brand_voice: Mapped[str | None] = mapped_column(nullable=True)
    target_audience: Mapped[str | None] = mapped_column(nullable=True)
    value_proposition: Mapped[str | None] = mapped_column(nullable=True)
    dos: Mapped[list[str]] = mapped_column(JSON, default=list)
    donts: Mapped[list[str]] = mapped_column(JSON, default=list)
    compliance_rules: Mapped[list[str]] = mapped_column(JSON, default=list)

    workspace: Mapped["Workspace"] = relationship(back_populates="brand_profile")
