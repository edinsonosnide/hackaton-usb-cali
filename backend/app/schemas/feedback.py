from datetime import date

from pydantic import BaseModel, Field

from app.models.common import FeedbackRating
from app.schemas.common import Timestamped


class FeedbackCreate(BaseModel):
    human_rating: FeedbackRating
    rating_reason: str | None = None
    platform_metrics: dict = Field(default_factory=dict)
    improvement_notes: str | None = None


class FeedbackResponse(Timestamped):
    workspace_id: str
    content_item_id: str
    human_rating: FeedbackRating
    rating_reason: str | None = None
    platform_metrics: dict
    improvement_notes: str | None = None


class WeeklyOptimizationRequest(BaseModel):
    week_start: date | None = None
    week_end: date | None = None
    min_feedback_items: int = 3


class WeeklyOptimizationResponse(BaseModel):
    week_start: date
    week_end: date
    feedback_count: int
    rating_distribution: dict[str, int]
    platform_distribution: dict[str, int]
    metric_averages: dict[str, float]
    recommendations: list[dict[str, str]]
    knowledge_item_id: str
