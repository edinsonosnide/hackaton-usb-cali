# ContentForge - Hackathon Pitch

## 1) Problem
PYMEs need consistent social content but usually lack a dedicated marketing team. The current process is slow, manual, and inconsistent: deciding topics, adapting formats, writing copy, and preparing assets takes too much time every week.

## 2) Solution
`ContentForge` is an AI-assisted content planning and production copilot for PYMEs.
It turns a campaign brief into ready-to-post content packages using a transparent multi-agent workflow.

Core output:
- Instagram Reel package
- Instagram Post package
- Facebook Post package

Each output can be produced in two modes:
- `ai_generated_asset` (prompt/spec package for generation tools)
- `human_production_guide` (frame-by-frame instructions for humans)

## 3) Why Now
AI content generation exists, but most tools optimize for broad scheduling suites. PYMEs need practical, explainable, production-ready workflows, not enterprise complexity.

## 4) Differentiation
1. Workspace isolation per brand
Each workspace keeps its own brand profile, constraints, history, and knowledge.

2. Explainable agent decisions
Users can see what each agent did and why.

3. Format-first planning
A Format Planner agent decides post type, dimensions, duration, and structure by objective and channel.

4. Dual execution mode
Same strategy can drive either AI generation or manual production.

## 5) Product Scope (MVP)
In scope:
- Campaign brief input
- Orchestrator + 2 specialist agents
- Approval workflow to `ready_to_post`
- Export packages for 3 formats (IG Reel, IG Post, Facebook Post)

Out of scope:
- Direct auto-posting APIs
- Full analytics suite
- Autonomous growth strategy without human review

Deployment approach:
- Dockerized API + worker + PostgreSQL on one Docker host VM (EC2), with project-managed backup/restore operations.

## 6) Demo Script (5-7 minutes)
1. Create workspace for a PYME brand.
2. Enter campaign brief (goal, audience, offer, tone).
3. Show orchestrator assigning tasks to specialist agents.
4. Review generated storyboard and format decisions.
5. Approve draft and export two package types:
- `human_production_guide` for reel
- `ai_generated_asset` for static post
6. Show trace log: what each agent decided and why.
7. Close with time-saved comparison (manual vs ContentForge workflow).

## 7) Business Value
- Reduces planning-to-ready-content cycle time.
- Improves consistency of brand messaging.
- Gives small teams a repeatable weekly content engine.

## 8) Success Metrics for Demo
- At least 20 usable drafts/week equivalent generated in simulation.
- At least 50% reduction in planning-to-ready-content time.
- At least 90% of generated outputs pass internal review checklist.

## 9) Risks and Mitigations
Risk: Generic/off-brand AI output.
Mitigation: Workspace brand knowledge + human approval gate.

Risk: Overengineered agent system.
Mitigation: Limit MVP to orchestrator + 2 specialists.

Risk: Inconsistent visual generation quality.
Mitigation: Keep human production guide as first-class output mode.

## 10) One-Line Pitch
`ContentForge` helps PYMEs go from campaign brief to ready-to-post social content faster, with explainable AI decisions and frame-level production guidance.
