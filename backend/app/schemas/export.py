from pydantic import BaseModel

from app.models.common import ExecutionMode, PlatformTarget
from app.schemas.common import Timestamped


class ExportCreate(BaseModel):
    package_type: PlatformTarget
    execution_mode: ExecutionMode


class ExportResponse(Timestamped):
    workspace_id: str
    content_item_id: str
    package_type: PlatformTarget
    version: int
    file_path: str
    checksum: str


class ExportCreateResponse(BaseModel):
    export_id: str
    package_type: PlatformTarget
    download_url: str
    version: int
