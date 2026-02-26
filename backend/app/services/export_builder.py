import json
from hashlib import sha256
from pathlib import Path

from fastapi import HTTPException

from app.core.config import settings
from app.models.common import ContentStatus, PlatformTarget
from app.models.content_item import ContentItem
from app.schemas.export import ExportCreate


def validate_export_request(content_item: ContentItem, payload: ExportCreate) -> None:
    if content_item.status not in {ContentStatus.approved, ContentStatus.ready_to_post}:
        raise HTTPException(status_code=409, detail="Content item must be approved before export")

    if payload.package_type != content_item.target_platform:
        raise HTTPException(status_code=409, detail="Package type must match content item target platform")

    if payload.execution_mode != content_item.execution_mode:
        raise HTTPException(status_code=409, detail="Execution mode mismatch with content item")

    _validate_platform_fields(content_item, payload.package_type)


def build_export_payload(
    *,
    workspace_id: str,
    content_item: ContentItem,
    payload: ExportCreate,
    version: int,
) -> dict:
    base_payload = {
        "workspace_id": workspace_id,
        "content_item_id": content_item.id,
        "package_type": payload.package_type.value,
        "execution_mode": payload.execution_mode.value,
        "version": version,
        "primary_angle": content_item.primary_angle,
        "format_spec": content_item.format_spec or {},
        "caption_draft": content_item.caption_draft,
        "hashtags": content_item.hashtags or [],
        "storyboard": content_item.storyboard or {},
    }
    return {
        "metadata": {
            "schema_version": "1.0",
            "status_at_export": content_item.status.value,
        },
        "payload": base_payload,
    }


def compute_export_signature(content_item: ContentItem, payload: ExportCreate) -> str:
    signature_input = {
        "content_item_id": content_item.id,
        "updated_at": content_item.updated_at.isoformat() if content_item.updated_at else None,
        "package_type": payload.package_type.value,
        "execution_mode": payload.execution_mode.value,
        "format_spec": content_item.format_spec or {},
        "caption_draft": content_item.caption_draft,
        "storyboard": content_item.storyboard or {},
        "hashtags": content_item.hashtags or [],
    }
    return sha256(json.dumps(signature_input, sort_keys=True).encode("utf-8")).hexdigest()


def persist_export_payload(relative_file_path: str, export_payload: dict) -> str:
    root = Path(settings.export_root_dir).resolve()
    out_path = (root / relative_file_path).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(export_payload, indent=2), encoding="utf-8")
    return str(out_path)


def _validate_platform_fields(content_item: ContentItem, package_type: PlatformTarget) -> None:
    format_spec = content_item.format_spec or {}
    storyboard = content_item.storyboard or {}

    if package_type == PlatformTarget.ig_reel:
        if format_spec.get("dimensions") and format_spec.get("dimensions") != "1080x1920":
            raise HTTPException(status_code=422, detail="ig_reel requires dimensions 1080x1920")
        if not storyboard.get("frames"):
            raise HTTPException(status_code=422, detail="ig_reel export requires storyboard frames")

    if package_type in {PlatformTarget.ig_post, PlatformTarget.fb_post} and not content_item.caption_draft:
        raise HTTPException(status_code=422, detail=f"{package_type.value} export requires caption draft")
