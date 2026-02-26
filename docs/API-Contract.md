# API Contract (MVP)

Base path: `/api/v1`

## 1) Workspaces

### POST `/workspaces`
Create workspace.

Request:
```json
{
  "name": "Cafe Luna",
  "industry": "food",
  "timezone": "America/Bogota"
}
```

Response `201`:
```json
{
  "id": "ws_123",
  "name": "Cafe Luna"
}
```

### GET `/workspaces/{workspaceId}`
Get workspace details.

## 2) Brand and Knowledge

### PUT `/workspaces/{workspaceId}/brand-profile`
Upsert brand profile.

### POST `/workspaces/{workspaceId}/knowledge-items`
Add knowledge item.

### GET `/workspaces/{workspaceId}/knowledge-items`
List knowledge items.

## 3) Campaign Briefs

### POST `/workspaces/{workspaceId}/campaign-briefs`
Create brief.

### GET `/workspaces/{workspaceId}/campaign-briefs/{briefId}`
Get brief.

## 4) Content Planning

### POST `/workspaces/{workspaceId}/content-plans`
Create weekly plan and trigger orchestration.

Request:
```json
{
  "campaign_brief_id": "cb_001",
  "week_start": "2026-03-02",
  "targets": ["ig_reel", "ig_post", "fb_post"],
  "execution_mode": "human_production_guide"
}
```

Response `202`:
```json
{
  "content_plan_id": "cp_001",
  "status": "draft",
  "workflow_run_id": "wr_001"
}
```

### GET `/workspaces/{workspaceId}/content-plans/{planId}`
Get plan with items.

## 5) Content Items

### GET `/workspaces/{workspaceId}/content-items/{itemId}`
Get single content item.

### PATCH `/workspaces/{workspaceId}/content-items/{itemId}`
Manual edits to caption/storyboard/spec.

### POST `/workspaces/{workspaceId}/content-items/{itemId}/approve`
Transition to `approved`.

### POST `/workspaces/{workspaceId}/content-items/{itemId}/reject`
Transition to `rejected` with reason.

## 6) Exports

### POST `/workspaces/{workspaceId}/content-items/{itemId}/exports`
Create export package.

Request:
```json
{
  "package_type": "ig_reel",
  "execution_mode": "human_production_guide"
}
```

Response `201`:
```json
{
  "export_id": "ex_001",
  "package_type": "ig_reel",
  "download_url": "https://...",
  "version": 1
}
```

### GET `/workspaces/{workspaceId}/exports/{exportId}`
Get export metadata.

## 7) Feedback

### POST `/workspaces/{workspaceId}/content-items/{itemId}/feedback`
Store post-performance and human rating.

## 8) Agent Traces

### GET `/workspaces/{workspaceId}/content-items/{itemId}/agent-runs`
List all agent runs for explainability.

## 9) Error Model
Common error body:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "target platform is required",
    "details": {}
  }
}
```

## 10) Security Notes
- Every endpoint requires workspace-scoped authorization.
- No endpoint may access artifacts outside `workspace_id`.
