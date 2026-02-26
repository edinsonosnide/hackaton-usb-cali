# Demo Checklist

## 1) Pre-Demo Setup
- Workspace pre-created with brand profile.
- At least one campaign brief prepared.
- Sample knowledge items loaded.
- Backup exported packages available locally.
- Run `docker compose exec api python /app/backend/scripts/seed_demo_data.py` before demo start.
- Keep `demo/run_demo_flow.ps1` ready for full scripted flow.

## 2) Live Demo Flow
1. Show workspace and brand profile.
2. Submit campaign brief.
3. Show agent trace with task ownership.
4. Open generated reel storyboard.
5. Approve content item.
6. Export Instagram Reel package.
7. Export Instagram Post or Facebook Post package.
8. Show `ai_generated_asset` vs `human_production_guide`.
9. Show how feedback is recorded.

## 3) Time Budget (7 Minutes)
- Intro/problem: 45s
- Workflow generation: 2m
- Agent trace and explainability: 1m
- Export outputs: 2m
- Value and close: 1m 15s
- Target total speaking time: 6m 30s (leave 30s buffer).

## 4) Proof Points to Emphasize
- Time saved from brief to package.
- Explainable decisions per agent.
- Production-ready outputs without API dependencies.

## 5) Backup Plan
- If generation fails live, use pre-generated artifacts.
- If UI fails, walk through exported package files.
- Keep one static screenshot per major step.
- Fallback artifact location: `demo/fallback/`.
