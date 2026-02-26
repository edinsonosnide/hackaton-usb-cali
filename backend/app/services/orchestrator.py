from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256

from sqlalchemy.orm import Session

from app.models.agent_run import AgentRun
from app.models.common import AgentRunStatus, ContentStatus, WorkflowRunStatus
from app.models.content_item import ContentItem
from app.models.content_plan import ContentPlan
from app.models.workflow_run import WorkflowRun


@dataclass
class OrchestrationResult:
    workflow_run_id: str
    content_plan_id: str
    status: str


def run_initial_workflow(
    db: Session,
    *,
    workspace_id: str,
    content_plan: ContentPlan,
    targets: list[str],
    execution_mode: str,
) -> OrchestrationResult:
    workflow_run = WorkflowRun(content_plan_id=content_plan.id, status=WorkflowRunStatus.running)
    db.add(workflow_run)
    db.flush()

    for target in targets:
        content_item = ContentItem(
            content_plan_id=content_plan.id,
            primary_angle=f"Auto angle for {target.value}",
            target_platform=target,
            execution_mode=execution_mode,
            format_spec={"target_platform": target.value},
            caption_draft=f"Draft caption for {target.value}",
            storyboard={"frames": []},
            hashtags=[],
            status=ContentStatus.draft,
        )
        db.add(content_item)
        db.flush()

        for agent_name in ("orchestrator", "format_planner", "storyboard_planner"):
            output_payload = {
                "agent": agent_name,
                "target": target.value,
                "content_item_id": content_item.id,
                "timestamp": datetime.utcnow().isoformat(),
            }
            run = AgentRun(
                workspace_id=workspace_id,
                content_item_id=content_item.id,
                agent_name=agent_name,
                input_snapshot={"target": target.value},
                output_snapshot=output_payload,
                reasoning_summary=f"{agent_name} prepared initial draft for {target.value}",
                status=AgentRunStatus.success,
            )
            db.add(run)

    workflow_run.status = WorkflowRunStatus.completed

    return OrchestrationResult(
        workflow_run_id=workflow_run.id,
        content_plan_id=content_plan.id,
        status=content_plan.status.value,
    )


def build_export_file_path(workspace_id: str, content_item_id: str, package_type: str, version: int) -> str:
    return f"exports/{workspace_id}/{content_item_id}/{package_type}/v{version}/package.json"


def calculate_checksum(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()
