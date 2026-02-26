# Agent Contracts

## 1) Shared Contract Rules
- Every agent call includes `workspace_context`.
- Every output must include `reasoning_summary` (short, human-readable).
- Every output must include `confidence` from 0.0 to 1.0.
- Every output must include `next_action` suggestion.

## 2) Workspace Context Object
```json
{
  "workspace_id": "ws_123",
  "brand_profile": {},
  "knowledge_refs": [],
  "campaign_brief": {},
  "constraints": {
    "allowed_platforms": ["ig_reel", "ig_post", "fb_post"],
    "execution_mode": "human_production_guide"
  },
  "feedback_optimization_notes": [
    {
      "source": "feedback_loop_v1",
      "title": "Weekly optimization 2026-02-20 to 2026-02-26",
      "rules": ["Start with a direct hook in frame 1"]
    }
  ]
}
```

## 3) Orchestrator Agent
Input:
- campaign brief
- desired targets
- execution mode
- prior feedback signals (optional)
- weekly optimization notes (optional, from workspace knowledge)

Output:
```json
{
  "plan": {
    "content_objective": "...",
    "pipeline_steps": ["format_planning", "storyboarding"]
  },
  "delegations": [
    {"agent": "format_planner", "task": "..."},
    {"agent": "storyboard_planner", "task": "..."}
  ],
  "reasoning_summary": "...",
  "confidence": 0.82,
  "next_action": "run_format_planner"
}
```

## 4) Format Planner Agent
Input:
- campaign goal
- audience
- brand voice
- target platform
- objective
- constraints

Output:
```json
{
  "format_decision": {
    "target_platform": "ig_reel",
    "content_type": "video",
    "duration_seconds": 25,
    "dimensions": "1080x1920",
    "frame_count": 8,
    "structure": ["hook", "problem", "solution", "cta"]
  },
  "reasoning_summary": "...",
  "confidence": 0.84,
  "next_action": "run_storyboard_planner"
}
```

## 5) Storyboard Planner Agent
Input:
- format decision
- campaign objective
- brand voice

Output:
```json
{
  "frames": [
    {
      "index": 1,
      "duration_seconds": 3,
      "visual_description": "...",
      "on_screen_text": "...",
      "voiceover": "...",
      "music_cue": "..."
    }
  ],
  "production_notes": ["..."],
  "reasoning_summary": "...",
  "confidence": 0.8,
  "next_action": "assemble_export_package"
}
```

## 6) Failure Contract
On failure, any agent returns:
```json
{
  "error": {
    "type": "AGENT_FAILURE",
    "message": "...",
    "retryable": true
  },
  "reasoning_summary": "..."
}
```

## 7) Human Override Rules
- User may edit any field in agent output.
- Manual edits are tracked as `human_override` events.
- Final exported package includes both generated and edited provenance.
