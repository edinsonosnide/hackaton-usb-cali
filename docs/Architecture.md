# Architecture

## 1) System Goal
Transform a campaign brief into ready-to-post content packages through an explainable multi-agent workflow.

## 2) High-Level Components
1. Web App
- Workspace management
- Brief input
- Draft review/approval
- Export center
- Agent trace viewer
- Stack: Next.js (React.js) + TypeScript + Tailwind CSS

2. Backend API
- Request validation
- Workflow orchestration
- State transitions
- Artifact storage references

2.1 Worker Service
- Async/background runtime for queue-driven tasks.
- Current implementation is a heartbeat placeholder process to keep deployment topology ready for SQS integration.

3. Orchestration Engine
- Runs content pipelines
- Calls specialist agents in sequence
- Persists reasoning traces and decisions

4. Agent Layer
- Orchestrator Agent
- Format Planner Agent
- Storyboard Planner Agent

5. Knowledge Layer
- Workspace-scoped brand profile
- Product facts and constraints
- Approved past examples
- Performance feedback notes
- Weekly optimization notes generated from feedback loop

6. Export Builder
- Builds standardized package outputs:
- Instagram Reel Package
- Instagram Post Package
- Facebook Post Package

7. Storage
- Relational database for entities and state
- Object storage for exported files and media references

8. Observability
- Agent run logs
- Workflow events
- Export audit entries

## 3) Design Principles
- Workspace isolation by default.
- Human approval gate before `ready_to_post`.
- Explainability over hidden automation.
- Deterministic state transitions.
- Output can target AI tools or humans.

## 4) Main Runtime Flow
1. User creates/updates campaign brief.
2. Orchestrator starts a workflow run.
3. Format Planner chooses structure/specs per target package.
4. Storyboard Planner produces frame-level guidance.
5. System assembles draft artifacts.
6. User reviews and edits.
7. User approves; state moves to `ready_to_post`.
8. Export Builder creates selected package files.
9. User downloads and posts manually.

## 5) Non-Goals for MVP
- Auto-publishing APIs.
- Enterprise multi-tenant controls.
- Autonomous strategy without human review.

## 6) Architecture Decisions (LOCKED)
- Frontend stack: Next.js (React.js) + TypeScript + Tailwind CSS.
- Frontend runtime: Dockerized Next.js service (port `3000`) in both local and prod compose.
- Backend API: FastAPI (Python 3.12).
- Agent orchestration: LangGraph (fallback allowed: plain orchestrator service if simplification is required during hackathon).
- Database: PostgreSQL.
- Database runtime (local and deploy): Dockerized PostgreSQL container.
- Async jobs: AWS SQS + Python worker service.
- File storage: AWS S3 (exports and artifacts).
- Auth: AWS Cognito (fallback allowed for demo-only: simple email/password auth).
- Infra as Code: AWS CloudFormation.
- Deployment target: Dockerized services (frontend + API + worker + PostgreSQL) on a single Docker host (EC2 VM), plus AWS S3 and AWS CloudWatch.
- Production compose definition: `docker-compose.prod.yml` at repository root.
- Product mode: no direct social auto-publishing in MVP.
- Output model: ready-to-post export packages only.
- Export targets in MVP:
- Instagram Reel Package
- Instagram Post Package
- Facebook Post Package
- Workflow model: human approval required before `ready_to_post`.
- Agent topology for MVP:
- 1 orchestrator agent
- 2 specialist agents (Format Planner and Storyboard Planner)
- Execution modes per artifact:
- `ai_generated_asset`
- `human_production_guide`
- Data boundary: strict workspace isolation (no cross-workspace data access).
- Explainability: every artifact must include agent provenance and task trace.

## 7) Open Implementation Details
- Naming conventions.
- Internal module boundaries.
- CI/CD workflow specifics.

## 8) Operational Risk Note (Accepted)
- Running PostgreSQL in Docker for deployment is accepted for this project.
- This trades simplicity for higher operational risk (backups, failover, upgrades are managed by us).
