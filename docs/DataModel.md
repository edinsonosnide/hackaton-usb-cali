# Data Model

## 1) Core Entities

## Workspace
- `id` (uuid)
- `name` (string)
- `owner_name` (string)
- `industry` (string)
- `timezone` (string)
- `created_at` (datetime)
- `updated_at` (datetime)

## BrandProfile
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `brand_voice` (text)
- `target_audience` (text)
- `value_proposition` (text)
- `dos` (json array)
- `donts` (json array)
- `compliance_rules` (json array)

## KnowledgeItem
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `type` (enum: fact, example, policy, note)
- `title` (string)
- `content` (text)
- `source` (string, optional)
- `created_at` (datetime)

## CampaignBrief
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `title` (string)
- `goal` (string)
- `audience` (text)
- `offer` (text)
- `tone` (string)
- `cta` (string)
- `constraints` (json)
- `status` (enum: draft, active, archived)
- `created_at` (datetime)

## ContentPlan
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `campaign_brief_id` (uuid, fk)
- `week_start` (date)
- `status` (enum: draft, in_review, approved, ready_to_post, rejected)
- `created_at` (datetime)

## ContentItem
- `id` (uuid)
- `content_plan_id` (uuid, fk)
- `primary_angle` (string)
- `target_platform` (enum: ig_reel, ig_post, fb_post)
- `execution_mode` (enum: ai_generated_asset, human_production_guide)
- `format_spec` (json)
- `caption_draft` (text)
- `storyboard` (json)
- `hashtags` (json array)
- `status` (enum: draft, in_review, approved, ready_to_post, rejected)

## AgentRun
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `content_item_id` (uuid, fk)
- `agent_name` (string)
- `input_snapshot` (json)
- `output_snapshot` (json)
- `reasoning_summary` (text)
- `started_at` (datetime)
- `finished_at` (datetime)
- `status` (enum: success, failed)

## ExportPackage
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `content_item_id` (uuid, fk)
- `package_type` (enum: ig_reel, ig_post, fb_post)
- `version` (int)
- `file_path` (string)
- `checksum` (string)
- `created_at` (datetime)

## FeedbackSignal
- `id` (uuid)
- `workspace_id` (uuid, fk)
- `content_item_id` (uuid, fk)
- `human_rating` (enum: good, ok, bad)
- `rating_reason` (text)
- `platform_metrics` (json)
- `improvement_notes` (text)
- `created_at` (datetime)

## Weekly Optimization Artifact (Stored in KnowledgeItem)
- Reuses `KnowledgeItem` with:
- `type = note`
- `source = feedback_loop_v1`
- `title = "Weekly optimization {week_start} to {week_end}"`
- `content` containing summary metrics + recommended prompt/rule updates.

## 2) Relationship Summary
- Workspace 1:N BrandProfile (MVP can enforce 1:1)
- Workspace 1:N KnowledgeItem
- Workspace 1:N CampaignBrief
- CampaignBrief 1:N ContentPlan
- ContentPlan 1:N ContentItem
- ContentItem 1:N AgentRun
- ContentItem 1:N ExportPackage
- ContentItem 1:N FeedbackSignal

## 3) Isolation Rules
- Every query must include `workspace_id` filter.
- No cross-workspace joins in business logic.
- Exports inherit `workspace_id` from source item.

## 4) Audit Requirements
- Persist who approved/rejected items.
- Persist timestamps for every state transition.
- Persist export version history per content item.
- Persist weekly optimization notes with explicit date windows for traceability.
