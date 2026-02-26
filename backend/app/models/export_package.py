from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.common import PlatformTarget, TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.content_item import ContentItem


class ExportPackage(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "export_packages"

    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False)
    content_item_id: Mapped[str] = mapped_column(ForeignKey("content_items.id", ondelete="CASCADE"), nullable=False)
    package_type: Mapped[PlatformTarget] = mapped_column(SAEnum(PlatformTarget), default=PlatformTarget.ig_reel)
    version: Mapped[int] = mapped_column(default=1)
    file_path: Mapped[str] = mapped_column(String(500), nullable=False)
    checksum: Mapped[str] = mapped_column(String(255), nullable=False)

    content_item: Mapped["ContentItem"] = relationship(back_populates="export_packages")
