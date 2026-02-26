from datetime import date

from pydantic import BaseModel, Field

from app.models.common import BriefStatus, ExecutionMode, PlatformTarget
from app.schemas.common import Timestamped


class CampaignBriefCreate(BaseModel):
    title: str
    goal: str
    audience: str
    offer: str
    tone: str
    cta: str
    constraints: dict = Field(default_factory=dict)
    status: BriefStatus = BriefStatus.active


class CampaignBriefResponse(Timestamped):
    workspace_id: str
    title: str
    goal: str
    audience: str
    offer: str
    tone: str
    cta: str
    constraints: dict
    status: BriefStatus


class ContentPlanCreate(BaseModel):
    campaign_brief_id: str
    week_start: date
    targets: list[PlatformTarget]
    execution_mode: ExecutionMode = ExecutionMode.human_production_guide


class ContentPlanResponse(Timestamped):
    workspace_id: str
    campaign_brief_id: str
    week_start: date
    status: str


class ContentPlanWithItemsResponse(ContentPlanResponse):
    content_items: list["ContentItemResponse"]


from app.schemas.content import ContentItemResponse  # noqa: E402
