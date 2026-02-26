from datetime import date, datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class APIModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ErrorResponse(APIModel):
    error: dict[str, Any]


class WorkflowRunResponse(APIModel):
    content_plan_id: str
    status: str
    workflow_run_id: str


class Timestamped(APIModel):
    id: str
    created_at: datetime | None = None
    updated_at: datetime | None = None


class DateValue(APIModel):
    value: date
