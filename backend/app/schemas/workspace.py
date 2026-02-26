from pydantic import BaseModel, Field

from app.schemas.common import APIModel, Timestamped


class WorkspaceCreate(BaseModel):
    name: str
    industry: str | None = None
    timezone: str = "UTC"
    owner_name: str | None = None


class WorkspaceResponse(Timestamped):
    name: str
    industry: str | None = None
    timezone: str
    owner_name: str | None = None


class BrandProfileUpsert(BaseModel):
    brand_voice: str | None = None
    target_audience: str | None = None
    value_proposition: str | None = None
    dos: list[str] = Field(default_factory=list)
    donts: list[str] = Field(default_factory=list)
    compliance_rules: list[str] = Field(default_factory=list)


class BrandProfileResponse(APIModel):
    id: str
    workspace_id: str
    brand_voice: str | None = None
    target_audience: str | None = None
    value_proposition: str | None = None
    dos: list[str]
    donts: list[str]
    compliance_rules: list[str]
