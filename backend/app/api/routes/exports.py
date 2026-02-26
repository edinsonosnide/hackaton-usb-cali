from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import get_content_item_or_404, get_db, get_workspace_or_404, require_workspace_scope
from app.models.common import ContentStatus
from app.models.export_package import ExportPackage
from app.schemas.export import ExportCreate, ExportCreateResponse, ExportResponse
from app.services.export_builder import (
    build_export_payload,
    compute_export_signature,
    persist_export_payload,
    validate_export_request,
)
from app.services.orchestrator import build_export_file_path

router = APIRouter(prefix="/workspaces/{workspace_id}", tags=["exports"], dependencies=[Depends(require_workspace_scope)])


@router.post("/content-items/{item_id}/exports", response_model=ExportCreateResponse, status_code=201)
def create_export(workspace_id: str, item_id: str, payload: ExportCreate, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)
    content_item = get_content_item_or_404(workspace_id, item_id, db)

    validate_export_request(content_item, payload)
    signature = compute_export_signature(content_item, payload)

    existing_export = db.scalar(
        select(ExportPackage)
        .where(
            ExportPackage.content_item_id == item_id,
            ExportPackage.package_type == payload.package_type,
            ExportPackage.checksum == signature,
        )
        .order_by(ExportPackage.version.desc())
    )
    if existing_export is not None:
        return ExportCreateResponse(
            export_id=existing_export.id,
            package_type=existing_export.package_type,
            download_url=f"/{existing_export.file_path}",
            version=existing_export.version,
        )

    current_version = db.scalar(
        select(func.max(ExportPackage.version)).where(ExportPackage.content_item_id == item_id)
    ) or 0
    version = current_version + 1

    file_path = build_export_file_path(workspace_id, item_id, payload.package_type.value, version)
    export_payload = build_export_payload(
        workspace_id=workspace_id,
        content_item=content_item,
        payload=payload,
        version=version,
    )
    persist_export_payload(file_path, export_payload)

    export = ExportPackage(
        workspace_id=workspace_id,
        content_item_id=item_id,
        package_type=payload.package_type,
        version=version,
        file_path=file_path,
        checksum=signature,
    )
    db.add(export)

    if content_item.status == ContentStatus.approved:
        content_item.status = ContentStatus.ready_to_post

    db.commit()
    db.refresh(export)

    return ExportCreateResponse(
        export_id=export.id,
        package_type=export.package_type,
        download_url=f"/{file_path}",
        version=export.version,
    )


@router.get("/exports/{export_id}", response_model=ExportResponse)
def get_export(workspace_id: str, export_id: str, db: Session = Depends(get_db)):
    get_workspace_or_404(workspace_id, db)

    export = db.scalar(
        select(ExportPackage).where(
            ExportPackage.id == export_id,
            ExportPackage.workspace_id == workspace_id,
        )
    )
    if export is None:
        raise HTTPException(status_code=404, detail="Export not found")

    return export
