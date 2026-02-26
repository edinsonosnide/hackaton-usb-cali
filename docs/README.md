# Documentation Index

This folder contains non-code project documentation for ContentForge.

## Current Status
- Architecture decisions are locked for MVP.
- Frontend stack is Next.js (React.js) + TypeScript + Tailwind CSS.
- Deployment model is Dockerized frontend + API + worker + PostgreSQL on one EC2 Docker host, plus S3 and CloudWatch.
- MVP does not auto-publish to social platforms; output is export packages for manual posting.
- Day 7-8 deliverables completed: export validation/versioning behavior and `docker-compose.prod.yml`.
- Day 9-10 deliverables completed: weekly feedback optimization endpoint and rule-update loop into workspace knowledge.

## Documents
- `Architecture.md`: system architecture and component responsibilities.
- `DataModel.md`: entities, relationships, and field-level definitions.
- `API-Contract.md`: REST API contracts for MVP.
- `Agent-Contracts.md`: orchestrator and specialist agent I/O contracts.
- `Export-Packages.md`: output package schemas and examples.
- `Workflow-And-States.md`: lifecycle states and transition rules.
- `Quality-Gates.md`: acceptance criteria and review checklist.
- `Execution-Plan-14D.md`: 14-day delivery plan.
- `Demo-Checklist.md`: live demo runbook.
- `Demo-Runbook.md`: command-by-command setup and scripted API demo flow.
- `Dry-Run-Day13.md`: rehearsal timings, narrative gaps, and fixes before final polish.
- `Slides-Outline.md`: pitch deck structure.
- `Risk-Register.md`: top delivery/product risks and mitigations.
- `UX-Flows-Day5.md`: implemented UX flows and interaction definitions for Day 5.
- `UX-Flows-Day6.md`: componentized Next.js UX and added item edit/export/feedback actions.

## Scope Reminder
- MVP does not auto-publish to social platforms.
- MVP outputs ready-to-post packages for manual posting.
- MVP supports three package types: Instagram Reel, Instagram Post, Facebook Post.
- Deployment decision: Dockerized API + worker + PostgreSQL on a single Docker host (EC2 VM).
