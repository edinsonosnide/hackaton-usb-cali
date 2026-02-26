import enum
from uuid import uuid4

from sqlalchemy import DateTime, Enum, String, func
from sqlalchemy.orm import Mapped, mapped_column


class TimestampMixin:
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class UUIDMixin:
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))


class ContentStatus(str, enum.Enum):
    draft = "draft"
    in_review = "in_review"
    approved = "approved"
    ready_to_post = "ready_to_post"
    rejected = "rejected"


class BriefStatus(str, enum.Enum):
    draft = "draft"
    active = "active"
    archived = "archived"


class PlanStatus(str, enum.Enum):
    draft = "draft"
    in_review = "in_review"
    approved = "approved"
    ready_to_post = "ready_to_post"
    rejected = "rejected"


class PlatformTarget(str, enum.Enum):
    ig_reel = "ig_reel"
    ig_post = "ig_post"
    fb_post = "fb_post"


class ExecutionMode(str, enum.Enum):
    ai_generated_asset = "ai_generated_asset"
    human_production_guide = "human_production_guide"


class AgentRunStatus(str, enum.Enum):
    success = "success"
    failed = "failed"


class FeedbackRating(str, enum.Enum):
    good = "good"
    ok = "ok"
    bad = "bad"


class WorkflowRunStatus(str, enum.Enum):
    queued = "queued"
    running = "running"
    completed = "completed"
    failed = "failed"
    cancelled = "cancelled"


class KnowledgeType(str, enum.Enum):
    fact = "fact"
    example = "example"
    policy = "policy"
    note = "note"
