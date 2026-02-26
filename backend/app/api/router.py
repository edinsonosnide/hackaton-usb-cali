from fastapi import APIRouter

from app.api.routes.agent_runs import router as agent_runs_router
from app.api.routes.campaign_briefs import router as campaign_briefs_router
from app.api.routes.content import router as content_router
from app.api.routes.exports import router as exports_router
from app.api.routes.feedback import router as feedback_router
from app.api.routes.workspaces import router as workspaces_router

api_router = APIRouter()
api_router.include_router(workspaces_router)
api_router.include_router(campaign_briefs_router)
api_router.include_router(content_router)
api_router.include_router(exports_router)
api_router.include_router(feedback_router)
api_router.include_router(agent_runs_router)
