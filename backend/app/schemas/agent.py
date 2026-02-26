from pydantic import BaseModel


class AgentRunResponse(BaseModel):
    id: str
    workspace_id: str
    content_item_id: str
    agent_name: str
    input_snapshot: dict
    output_snapshot: dict
    reasoning_summary: str | None = None
    started_at: str | None = None
    finished_at: str | None = None
    status: str

    model_config = {"from_attributes": True}
