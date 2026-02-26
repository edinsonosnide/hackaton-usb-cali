# Export Packages

## 1) Package Principles
- Every package is self-contained.
- Every package includes: objective, audience, platform, execution mode, final assets, checklist.
- Every package has a version and provenance section.

## 2) Common Envelope
```json
{
  "package_id": "ex_001",
  "workspace_id": "ws_123",
  "content_item_id": "ci_001",
  "package_type": "ig_reel",
  "execution_mode": "human_production_guide",
  "version": 1,
  "generated_at": "2026-02-26T22:00:00Z",
  "provenance": {
    "agents": ["orchestrator", "format_planner", "storyboard_planner"],
    "human_overrides": 2
  }
}
```

## 3) Instagram Reel Package
Required sections:
- Hook
- Reel objective
- Duration and dimensions
- Frame-by-frame plan
- Caption variants
- CTA variants
- Hashtag set
- Posting checklist

Example payload:
```json
{
  "format": {"dimensions": "1080x1920", "duration_seconds": 25, "fps": 30},
  "frames": [
    {"index": 1, "time": "0-3", "visual": "...", "text": "...", "voiceover": "...", "music": "..."}
  ],
  "caption_variants": ["...", "..."],
  "cta_options": ["...", "..."],
  "hashtags": ["#...", "#..."],
  "posting_checklist": ["cover selected", "caption finalized", "cta verified"]
}
```

## 4) Instagram Post Package
Required sections:
- Post objective
- Post format (single image or carousel)
- Slide/image plan
- Caption variants
- Hashtags
- CTA
- Posting checklist

## 5) Facebook Post Package
Required sections:
- Post objective
- Copy variants (short and long)
- Suggested media direction
- CTA options
- Optional link placement guidance
- Posting checklist

## 6) Execution Modes

## ai_generated_asset
- Includes model prompts and generation parameters.
- Includes content safety notes.

## human_production_guide
- Includes frame-by-frame or shot-by-shot instructions.
- Includes manual production notes.

## 7) File Outputs
Suggested deliverables per export:
- `package.json` (structured payload)
- `README.md` (human-readable summary)
- `checklist.md` (pre-post validation)

## 8) Versioning Rules
- Increment version on any user edit after generation.
- Keep immutable export history.
- Do not overwrite prior exported package versions.
- Repeated export requests with unchanged item data and same inputs must return the existing version (idempotent).

## 9) Validation Rules
- Export is allowed only when item status is `approved` or `ready_to_post`.
- `package_type` must match the content item's `target_platform`.
- `execution_mode` must match the content item's execution mode.
- `ig_reel` export requires storyboard frames.
- `ig_post` and `fb_post` exports require caption text.

## 10) Runtime Output Location
- API writes generated export payloads under runtime storage:
- `<CONTENTFORGE_EXPORT_ROOT_DIR>/exports/{workspace_id}/{content_item_id}/{package_type}/v{version}/package.json`
