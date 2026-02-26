export type Workspace = {
  id: string;
  name: string;
  industry?: string;
  timezone: string;
};

export type CampaignBrief = {
  id: string;
  title: string;
};

export type PlatformTarget = "ig_reel" | "ig_post" | "fb_post";
export type ExecutionMode = "ai_generated_asset" | "human_production_guide";
export type ContentStatus = "draft" | "in_review" | "approved" | "ready_to_post" | "rejected";

export type ContentItem = {
  id: string;
  primary_angle: string;
  target_platform: PlatformTarget;
  execution_mode: ExecutionMode;
  status: ContentStatus;
  caption_draft: string | null;
  hashtags?: string[];
};

export type ContentPlan = {
  id: string;
  week_start: string;
  status: string;
  content_items: ContentItem[];
};

export type AgentRun = {
  id: string;
  agent_name: string;
  reasoning_summary: string | null;
  status: string;
  output_snapshot: Record<string, unknown>;
};

export type FeedbackRating = "good" | "ok" | "bad";
