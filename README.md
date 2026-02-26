# Social Content Engine - Project Definition

## 0) Brutal Reality Check (Read First)
- "Automate the marketing guy's thinking" is too broad. We can automate workflow and first drafts, not strategic judgment.
- For this hackathon MVP, we will not connect to social platform APIs.
- We produce ready-to-post assets and posting instructions, not direct publishing.
- If growth is measured only by vanity metrics (views/likes), product decisions will drift.
- A full multi-agent system on day one is likely overengineering for a hackathon; start with 1 orchestrator + 2 specialist agents.

## 1) Problem Statement
- Teams lose time deciding what to post, creating drafts, adapting copy per platform, and publishing consistently.
- We need a system that turns campaign goals into platform-ready draft posts with approval and scheduling.
- Target user for MVP: PYMEs (small and medium-sized businesses) managing one brand, not agencies/multi-tenant yet.

## 2) Non-Negotiable Goals
- Primary outcome: produce approved, ready-to-post content consistently across selected channels.
- Constraints: hackathon scope, solo/small team build, minimal ops overhead.
- Success metrics (MVP):
- Generate at least 20 usable post drafts/week.
- Cut planning-to-publish time by at least 50%.
- Achieve at least 90% on-time scheduled publishes for supported platforms.

## 3) Scope (MVP Only)
In scope:
- Campaign brief input (goal, audience, product, tone, CTA)
- Content ideation pipeline (post ideas -> draft copy -> platform variants)
- Approval workflow (draft, approved, rejected, ready_to_post)
- Frame-by-frame storyboard output for reels/short videos
- Optional generated visual drafts using free/open models
- Basic logs and traceability of agent decisions
- Workspace isolation (each workspace has separate data, settings, and outcomes)
- Agent task transparency (show what each agent did and why)

Out of scope (for now):
- Fully autonomous "growth strategy AI"
- Complex performance attribution modeling
- Direct auto-posting integrations
- Engagement bots (likes/comments/follows/DM automation)

## 4) Compliance + Platform Constraints
- No platform auth is needed in MVP because we do not publish automatically.
- We still model platform constraints (caption limits, aspect ratio, duration guidance) in output templates.
- We reject any design that requires bypassing policy safeguards.

## 5) User Journey
1. Define campaign brief (business goal, audience, offer, constraints)
2. Generate weekly content ideas
3. Create post drafts and platform-specific variants
4. Review and approve/reject drafts
5. Schedule approved posts
6. Export ready-to-post package per platform
7. Human posts manually on social platform
8. Log outcomes and iterate next week's briefs

## 6) Architecture Draft
- Frontend: lightweight dashboard for briefs, drafts, approvals, calendar
- Backend/API: orchestration service for generation and workflow
- AI layer: orchestrator + specialist agents with explicit responsibilities
- Job scheduler/queue: handles generation workflows and optional timed reminders
- Storage: workspace-scoped briefs, drafts, variants, status history, outcome signals
- Connectors: replaced in MVP by export templates (Instagram Reel, Instagram Post, Facebook Post packages)
- Auth + secrets: minimal for MVP (no platform tokens stored)
- Deployment: one cloud environment for hackathon demo
- Observability: job logs, agent trace logs, export audit trail

### 6.1 Workspace Model
- A workspace is the isolation unit for one brand/company workflow.
- Each workspace has:
- Brand profile (voice, audience, product, do/don't rules)
- Shared knowledge base used by all agents in that workspace
- Connected social accounts and platform settings
- Performance history (what was published and how it performed)
- No cross-workspace data leakage.

### 6.2 Agent Model (Your Idea, Structured)
- Main Orchestrator Agent:
- Receives user request and campaign objective
- Plans pipeline, calls specialist agents, merges outputs
- Logs decisions and exposes reasoning summary
- Specialist Agent: Format Planner
- Chooses length, frame count, and media mix per platform
- Decides final format/size specs (post vs carousel vs reel/video, dimensions, duration, frame count) per objective and channel
- Specialist Agent: Storyboard Planner
- Designs scene/frame flow for reel/carousel
- Produces frame-by-frame script for demo delivery

### 6.3 Agent UX Requirements
- User can chat with each agent directly.
- UI shows active agent, current task, inputs, output, and status.
- Every generated artifact includes provenance (which agent created it).
- Human can override any agent output before scheduling/publishing.
- Every artifact exposes execution mode: `ai_generated_asset` or `human_production_guide`.

### 6.4 Shared Knowledge Base Per Workspace
- Contains:
- Brand voice guide
- Product facts/features
- Past campaigns and approved examples
- Compliance constraints (claims you can/can't make)
- Retrieval is workspace-scoped only.

### 6.5 Learning Loop (Brutal and Realistic)
- "Learning" should mean controlled adaptation, not autonomous self-training.
- After each publish cycle, store:
- Platform metrics (reach, saves, CTR, watch time if available)
- Human rating (good/ok/bad) with reasons
- Feed these signals into prompt/ranking updates for future drafts.
- For MVP, use rule/prompt tuning based on outcomes, not online model fine-tuning.

### 6.6 Output Modes
- Mode A: AI generation input (prompts/specs for image/video generation tools).
- Mode B: Human production guide (frame-by-frame or shot-by-shot instructions).
- The system can choose either mode per content item; AI generation is optional.

## 7) Core Risks (Brutal)
- Weak format decisions (size, length, structure) reduce content performance quickly.
- Agent orchestration complexity is underestimated (most likely failure point).
- AI output quality can be generic/off-brand without good briefs and constraints.
- Generated visual quality may be inconsistent with free models.
- Timezone/scheduling bugs can destroy trust quickly.

## 8) Build Plan
Phase 1: Workspace model + main orchestrator.
Phase 2: Add storyboard + format planner + frame-by-frame output.
Phase 3: Approval workflow + export templates for 3 platforms.
Phase 4: Optional image generation + quality checks.
Phase 5: Add feedback loop for next-draft improvement + demo script.

## 9) Day 1-2 Decision Closure
- Demo mode: single-brand workspace for hackathon.
- Content support: text + image draft support; video output is storyboard-first.
- Approval policy: manual final approval is mandatory before `ready_to_post`.
- MVP specialist agents (beyond orchestrator): Format Planner and Storyboard Planner.
- Internal quality scoring: use rubric in `docs/Quality-Gates.md` (Brand fit, Clarity, Hook strength, CTA quality, Production feasibility).
- Judging criteria note: if official scoring weights are unknown, default demo emphasis is innovation (30%), execution quality (40%), business impact (30%).

## 10) First Decisions (Locked)
- App name: `ContentForge`
- Target user (specific): PYMEs (small and medium-sized businesses) with limited marketing capacity that need weekly social content planning for one brand.
- MVP deadline: 14 days from project start (hackathon demo-ready).
- Export template #1: Instagram Reel Package (caption variants, hook, CTA, frame-by-frame storyboard, format specs).
- Export template #2: Instagram Post Package (caption variants, carousel/image guidance, hashtag set, CTA, posting checklist).
- Export template #3: Facebook Post Package (copy variants, link/post structure, CTA options, visual guidance, posting checklist).
- MVP specialist agent #1: Format Planner Agent (decides post type, dimensions, duration, frame count, structure).
- MVP specialist agent #2: Storyboard Planner Agent (creates shot-by-shot/frame-by-frame production guide).
- Must-have feature 1: Workspace isolation with shared knowledge base per brand.
- Must-have feature 2: Orchestrator + 2 specialist agents with visible task trace and editable outputs.
- Must-have feature 3: Export-ready package generation in two modes (`ai_generated_asset`, `human_production_guide`).
- One thing we will NOT build: Automatic publishing/API integrations to social platforms in MVP.
- Deployment decision: Dockerized API + worker + PostgreSQL on a single Docker host VM (EC2), with managed backups by project team.

## 11) Market Landscape and Differentiation (As of 2026-02-26)

### 11.1 What Already Exists
- Social management tools already provide AI content generation, rewriting, scheduling, and approval workflows.
- Representative products: Buffer AI Assistant, Hootsuite OwlyWriter AI, Sprout Social AI Assist, Jasper Campaign tools, Predis.ai, HubSpot AI social tools, Later Caption Writer, Canva AI social generators.
- Conclusion: "AI social content generation" is a crowded market, not a new category.

### 11.2 Our Scope vs Existing Tools
- We are not trying to beat enterprise suites on broad feature coverage.
- We focus on a narrow, demoable wedge for PYMEs:
- Workspace-isolated brand knowledge + transparent agent reasoning + production-ready exports.
- No direct auto-publishing in MVP (manual posting by humans).

### 11.3 Clear Product Differentiators
- Multi-agent transparency:
- User can inspect what each agent decided and why.
- Dual execution mode per artifact:
- `ai_generated_asset` for model-ready prompts/specs.
- `human_production_guide` for frame-by-frame manual production.
- Format-first intelligence:
- Format Planner explicitly selects structure, size, and duration by objective and platform.
- Workspace memory:
- Shared brand knowledge and feedback history scoped per workspace with no cross-workspace leakage.

### 11.4 What We Explicitly Do Not Compete On (MVP)
- Full social suite replacement (publishing, deep analytics, CRM, inbox moderation).
- Large connector ecosystem and enterprise governance features.
- Autonomous growth strategy generation without human oversight.

### 11.5 Positioning Statement
- `ContentForge` is an AI-assisted social content planning and production copilot for PYMEs.
- It helps small teams move from campaign brief to ready-to-post assets faster, with explainable agent decisions and frame-level production guidance.

## 12) Documentation Map
- Full documentation index: `docs/README.md`
- Architecture: `docs/Architecture.md`
- Data model: `docs/DataModel.md`
- API contract: `docs/API-Contract.md`
- Agent contracts: `docs/Agent-Contracts.md`
- Export package specs: `docs/Export-Packages.md`
- Workflow and states: `docs/Workflow-And-States.md`
- Quality gates: `docs/Quality-Gates.md`
- 14-day plan: `docs/Execution-Plan-14D.md`
- Demo runbook: `docs/Demo-Checklist.md`
- Slide outline: `docs/Slides-Outline.md`
- Risk register: `docs/Risk-Register.md`
