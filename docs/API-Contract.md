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
Get plan with nested content items.

## 5) Content Items

### GET `/workspaces/{workspaceId}/content-items/{itemId}`
Get single content item.

### PATCH `/workspaces/{workspaceId}/content-items/{itemId}`
Manual edits to caption/storyboard/spec.

### POST `/workspaces/{workspaceId}/content-items/{itemId}/submit-review`
Transition to `in_review` after required agent outputs exist.

### POST `/workspaces/{workspaceId}/content-items/{itemId}/approve`
Transition to `approved` (allowed only from `in_review`).

### POST `/workspaces/{workspaceId}/content-items/{itemId}/reject`
Transition to `rejected` with reason (allowed only from `in_review`).

## 6) Exports

### POST `/workspaces/{workspaceId}/content-items/{itemId}/exports`
Create export package.
If export validation succeeds for an `approved` item, item status transitions to `ready_to_post`.
If the item has not changed since the last export with the same inputs, the endpoint returns the existing export/version (idempotent behavior).

Request:
```json
{
  "package_type": "ig_reel",
  "execution_mode": "human_production_guide"
}
```
`execution_mode` must match the content item mode.

Validation rules:
- Content item status must be `approved` or `ready_to_post`.
- `package_type` must match content item `target_platform`.
- `execution_mode` must match content item `execution_mode`.
- `ig_reel` requires storyboard frames and valid reel format constraints.
- `ig_post` and `fb_post` require non-empty caption draft.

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

Request:
```json
{
  "human_rating": "ok",
  "rating_reason": "hook was weak",
  "platform_metrics": {"reach": 1240, "watch_time_seconds": 8.2},
  "improvement_notes": "use stronger opening"
}
```

Validation notes:
- `human_rating` is required.
- `platform_metrics` should include at least one numeric metric for useful optimization.

### POST `/workspaces/{workspaceId}/feedback/weekly-optimization`
Build weekly optimization recommendations from stored feedback and persist them as a workspace knowledge note.

Request:
```json
{
  "week_start": "2026-02-20",
  "week_end": "2026-02-26",
  "min_feedback_items": 3
}
```

Response `201`:
```json
{
  "week_start": "2026-02-20",
  "week_end": "2026-02-26",
  "feedback_count": 6,
  "rating_distribution": {"good": 2, "ok": 3, "bad": 1},
  "platform_distribution": {"ig_reel": 3, "ig_post": 2, "fb_post": 1},
  "metric_averages": {"reach": 1440.5, "watch_time_seconds": 7.8},
  "recommendations": [
    {
      "title": "Strengthen first-frame hook",
      "rule": "Start with a direct problem statement in frame 1 and keep it under 8 words.",
      "reason": "Detected keyword 'hook' in feedback."
    }
  ],
  "knowledge_item_id": "ki_001"
}
```

Validation notes:
- Requires at least `min_feedback_items` feedback rows in the selected window.
- `week_end` must be on or after `week_start`.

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
- Every workspace-scoped endpoint requires `X-Workspace-Id` header matching `{workspaceId}`.
- No endpoint may access artifacts outside `workspace_id`.
