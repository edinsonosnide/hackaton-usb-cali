import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sqlalchemy import select

CURRENT_FILE = Path(__file__).resolve()
BACKEND_ROOT = CURRENT_FILE.parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app import models  # noqa: F401
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.brand_profile import BrandProfile
from app.models.campaign_brief import CampaignBrief
from app.models.common import (
    BriefStatus,
    ContentStatus,
    ExecutionMode,
    FeedbackRating,
    KnowledgeType,
    PlatformTarget,
)
from app.models.content_item import ContentItem
from app.models.content_plan import ContentPlan
from app.models.export_package import ExportPackage
from app.models.feedback_signal import FeedbackSignal
from app.models.knowledge_item import KnowledgeItem
from app.models.workspace import Workspace
from app.schemas.export import ExportCreate
from app.services.export_builder import (
    build_export_payload,
    compute_export_signature,
    persist_export_payload,
)
from app.services.feedback_loop import build_weekly_optimization, serialize_optimization_note
from app.services.orchestrator import build_export_file_path, run_initial_workflow


WORKSPACE_NAME = os.getenv("CONTENTFORGE_DEMO_WORKSPACE_NAME", "ContentForge Demo PYME")


def monday_of_current_week() -> datetime.date:
    today = datetime.now(timezone.utc).date()
    return today - timedelta(days=today.weekday())


def ensure_workspace(db) -> Workspace:
    workspace = db.scalar(select(Workspace).where(Workspace.name == WORKSPACE_NAME))
    if workspace is None:
        workspace = Workspace(
            name=WORKSPACE_NAME,
            owner_name="Demo Team",
            industry="Food & Beverage",
            timezone="America/Bogota",
        )
        db.add(workspace)
        db.flush()
    return workspace


def ensure_brand_profile(db, workspace_id: str) -> None:
    profile = db.scalar(select(BrandProfile).where(BrandProfile.workspace_id == workspace_id))
    if profile is None:
        profile = BrandProfile(workspace_id=workspace_id)
        db.add(profile)

    profile.brand_voice = "Warm, practical, community-focused"
    profile.target_audience = "Young professionals in Cali looking for healthy lunch options."
    profile.value_proposition = "Affordable healthy meals delivered fast for office lunch breaks."
    profile.dos = [
        "Lead with a concrete customer pain point",
        "Use clear CTA with one action verb",
        "Keep social proof specific and short",
    ]
    profile.donts = [
        "No exaggerated health claims",
        "No clickbait promises",
    ]
    profile.compliance_rules = [
        "Avoid medical claims",
        "Avoid unsupported guarantees",
    ]


def ensure_knowledge_items(db, workspace_id: str) -> None:
    existing_titles = set(
        db.scalars(
            select(KnowledgeItem.title).where(
                KnowledgeItem.workspace_id == workspace_id,
                KnowledgeItem.source == "demo_seed_v1",
            )
        ).all()
    )
    seed_items = [
        (
            "Top product offer",
            "This week we promote 'Lunch Combo 2x1' from 12:00 to 14:00 for weekday pickups.",
        ),
        (
            "Audience insight",
            "Audience reacts better to direct hooks about saving time and staying healthy at work.",
        ),
        (
            "Brand constraint",
            "Always include neighborhood mention when targeting local audiences in Cali.",
        ),
    ]
    for title, content in seed_items:
        if title in existing_titles:
            continue
        db.add(
            KnowledgeItem(
                workspace_id=workspace_id,
                type=KnowledgeType.note,
                title=title,
                content=content,
                source="demo_seed_v1",
            )
        )


def ensure_campaign_brief(db, workspace_id: str) -> CampaignBrief:
    title = "Week Demo - Lunch Combo Push"
    brief = db.scalar(
        select(CampaignBrief).where(CampaignBrief.workspace_id == workspace_id, CampaignBrief.title == title)
    )
    if brief is None:
        brief = CampaignBrief(
            workspace_id=workspace_id,
            title=title,
            goal="Increase weekday lunch orders by 20% in two weeks",
            audience="Office workers in Cali downtown, age 22-40",
            offer="2x1 lunch combo with free lemonade",
            tone="Friendly and direct",
            cta="Order before 1PM",
            constraints={"supports_local_pickup": True, "no_medical_claims": True},
            status=BriefStatus.active,
        )
        db.add(brief)
        db.flush()
    return brief


def ensure_content_plan_and_items(db, workspace_id: str, brief: CampaignBrief) -> ContentPlan:
    week_start = monday_of_current_week()
    plan = db.scalar(
        select(ContentPlan).where(
            ContentPlan.workspace_id == workspace_id,
            ContentPlan.campaign_brief_id == brief.id,
            ContentPlan.week_start == week_start,
        )
    )
    if plan is None:
        plan = ContentPlan(
            workspace_id=workspace_id,
            campaign_brief_id=brief.id,
            week_start=week_start,
        )
        db.add(plan)
        db.flush()
        run_initial_workflow(
            db,
            workspace_id=workspace_id,
            content_plan=plan,
            targets=[PlatformTarget.ig_reel, PlatformTarget.ig_post, PlatformTarget.fb_post],
            execution_mode=ExecutionMode.human_production_guide,
        )
    return plan


def normalize_item_content(item: ContentItem) -> None:
    if item.target_platform == PlatformTarget.ig_reel:
        item.format_spec = {
            "target_platform": "ig_reel",
            "dimensions": "1080x1920",
            "duration_seconds": 24,
            "structure": ["hook", "problem", "solution", "cta"],
        }
        item.caption_draft = "Lunch break is short. Your healthy combo is ready in minutes. Order before 1PM."
        item.storyboard = {
            "frames": [
                {"index": 1, "time": "0-3", "visual": "Busy office clock", "text": "No time for lunch?"},
                {"index": 2, "time": "3-8", "visual": "Fresh combo served", "text": "2x1 healthy combo"},
                {"index": 3, "time": "8-15", "visual": "Pickup counter", "text": "Ready fast in Cali"},
                {"index": 4, "time": "15-24", "visual": "Customer eating", "text": "Order before 1PM"},
            ]
        }
        item.hashtags = ["#Cali", "#LunchBreak", "#HealthyFood"]
    elif item.target_platform == PlatformTarget.ig_post:
        item.format_spec = {
            "target_platform": "ig_post",
            "dimensions": "1080x1350",
            "content_type": "carousel",
            "slides": 3,
        }
        item.caption_draft = "Slide 1: lunch pain. Slide 2: combo value. Slide 3: clear CTA to order before 1PM."
        item.storyboard = {"slides": ["pain", "offer", "cta"]}
        item.hashtags = ["#CaliFood", "#LunchPromo", "#OfficeLunch"]
    else:
        item.format_spec = {
            "target_platform": "fb_post",
            "content_type": "image+text",
        }
        item.caption_draft = "Cali downtown team: get your 2x1 lunch combo today. Pickup fast and eat better."
        item.storyboard = {"notes": ["Use real meal photo", "Include pickup location"]}
        item.hashtags = ["#Cali", "#LunchDeal"]


def ensure_exports(db, workspace_id: str, items: list[ContentItem]) -> int:
    created_or_reused = 0
    for item in items:
        normalize_item_content(item)
        if item.status != ContentStatus.ready_to_post:
            item.status = ContentStatus.ready_to_post

        payload_package_type = item.target_platform
        payload_mode = item.execution_mode

        export_request = ExportCreate(package_type=payload_package_type, execution_mode=payload_mode)
        signature = compute_export_signature(content_item=item, payload=export_request)
        existing = db.scalar(
            select(ExportPackage).where(
                ExportPackage.content_item_id == item.id,
                ExportPackage.package_type == payload_package_type,
                ExportPackage.checksum == signature,
            )
        )
        if existing is not None:
            created_or_reused += 1
            continue

        current_version = (
            db.scalar(select(ExportPackage.version).where(ExportPackage.content_item_id == item.id).order_by(ExportPackage.version.desc()))
            or 0
        )
        next_version = current_version + 1
        rel_path = build_export_file_path(workspace_id, item.id, payload_package_type.value, next_version)
        export_payload = build_export_payload(
            workspace_id=workspace_id,
            content_item=item,
            payload=export_request,
            version=next_version,
        )
        persist_export_payload(rel_path, export_payload)
        db.add(
            ExportPackage(
                workspace_id=workspace_id,
                content_item_id=item.id,
                package_type=payload_package_type,
                version=next_version,
                file_path=rel_path,
                checksum=signature,
            )
        )
        created_or_reused += 1
    return created_or_reused


def ensure_feedback_and_optimization(db, workspace_id: str, items: list[ContentItem]) -> str | None:
    item_ids = [item.id for item in items]
    existing_feedback_ids = set(
        db.scalars(
            select(FeedbackSignal.content_item_id).where(
                FeedbackSignal.workspace_id == workspace_id,
                FeedbackSignal.content_item_id.in_(item_ids),
            )
        ).all()
    )

    for item in items:
        if item.id in existing_feedback_ids:
            continue
        db.add(
            FeedbackSignal(
                workspace_id=workspace_id,
                content_item_id=item.id,
                human_rating=FeedbackRating.ok if item.target_platform != PlatformTarget.ig_reel else FeedbackRating.good,
                rating_reason="Hook was good but CTA clarity can improve",
                platform_metrics={"reach": 1200, "watch_time_seconds": 8.4},
                improvement_notes="Try shorter first line and stronger CTA.",
            )
        )

    db.flush()

    week_start = monday_of_current_week()
    week_end = week_start + timedelta(days=6)
    title = f"Weekly optimization {week_start.isoformat()} to {week_end.isoformat()}"
    existing_note = db.scalar(
        select(KnowledgeItem).where(
            KnowledgeItem.workspace_id == workspace_id,
            KnowledgeItem.title == title,
            KnowledgeItem.source == "feedback_loop_v1",
        )
    )
    if existing_note is not None:
        return existing_note.id

    feedback_rows = [
        {
            "human_rating": row.human_rating,
            "rating_reason": row.rating_reason,
            "platform_metrics": row.platform_metrics or {},
            "improvement_notes": row.improvement_notes,
            "target_platform": row.target_platform,
        }
        for row in db.execute(
            select(
                FeedbackSignal.human_rating,
                FeedbackSignal.rating_reason,
                FeedbackSignal.platform_metrics,
                FeedbackSignal.improvement_notes,
                ContentItem.target_platform,
            )
            .join(ContentItem, ContentItem.id == FeedbackSignal.content_item_id)
            .where(FeedbackSignal.workspace_id == workspace_id)
        ).all()
    ]
    if len(feedback_rows) < 3:
        return None

    optimization = build_weekly_optimization(feedback_rows)
    note = serialize_optimization_note(optimization)
    knowledge = KnowledgeItem(
        workspace_id=workspace_id,
        type=KnowledgeType.note,
        title=title,
        content=note,
        source="feedback_loop_v1",
    )
    db.add(knowledge)
    db.flush()
    return knowledge.id


def main() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        workspace = ensure_workspace(db)
        ensure_brand_profile(db, workspace.id)
        ensure_knowledge_items(db, workspace.id)
        brief = ensure_campaign_brief(db, workspace.id)
        plan = ensure_content_plan_and_items(db, workspace.id, brief)

        items = list(
            db.scalars(
                select(ContentItem).where(ContentItem.content_plan_id == plan.id).order_by(ContentItem.created_at.asc())
            ).all()
        )
        exports_count = ensure_exports(db, workspace.id, items)
        optimization_note_id = ensure_feedback_and_optimization(db, workspace.id, items)

        db.commit()

        result = {
            "workspace_id": workspace.id,
            "campaign_brief_id": brief.id,
            "content_plan_id": plan.id,
            "content_item_ids": [item.id for item in items],
            "exports_ready_count": exports_count,
            "weekly_optimization_note_id": optimization_note_id,
        }
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
