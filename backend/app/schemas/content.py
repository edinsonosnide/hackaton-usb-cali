from pydantic import BaseModel

from app.models.common import ContentStatus, ExecutionMode, PlatformTarget
from app.schemas.common import Timestamped


class ContentItemPatch(BaseModel):
    caption_draft: str | None = None
    format_spec: dict | None = None
    storyboard: dict | None = None
    hashtags: list[str] | None = None


class ContentItemResponse(Timestamped):
    content_plan_id: str
    primary_angle: str
    target_platform: PlatformTarget
    execution_mode: ExecutionMode
    format_spec: dict
    caption_draft: str | None = None
    storyboard: dict
    hashtags: list[str]
    status: ContentStatus


class ContentRejectRequest(BaseModel):
    reason: str
