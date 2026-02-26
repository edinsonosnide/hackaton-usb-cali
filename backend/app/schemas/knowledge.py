from pydantic import BaseModel

from app.models.common import KnowledgeType
from app.schemas.common import Timestamped


class KnowledgeItemCreate(BaseModel):
    type: KnowledgeType = KnowledgeType.note
    title: str
    content: str
    source: str | None = None


class KnowledgeItemResponse(Timestamped):
    workspace_id: str
    type: KnowledgeType
    title: str
    content: str
    source: str | None = None
