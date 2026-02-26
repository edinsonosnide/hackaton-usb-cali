# Execution Plan - 14 Days

## Status Snapshot (As of 2026-02-26)
- Day 1-2: completed (scope and acceptance criteria documented).
- Day 3-4: completed (data model, API contract, and agent contracts documented).
- Day 5-6: completed (Next.js UX flow implemented and documented).
- Day 7-8: completed (export validation/versioning implemented and `docker-compose.prod.yml` added).
- Day 9-10: completed (weekly feedback optimization API and rule-update flow documented).
- Day 11-12: completed (demo seed script, scripted API flow, runbook, and fallback artifacts prepared).
- Day 13: completed (two timed dry runs executed and narrative gaps logged in `docs/Dry-Run-Day13.md`).
- Frontend dockerization completed: Next.js service added to `docker-compose.yml` and `docker-compose.prod.yml`.
- Next focus: Day 14 (final polish).

## Day 1-2: Foundation
- Finalize docs and decisions.
- Confirm scope lock and out-of-scope list.
- Define acceptance criteria.
- Completion gate: acceptance criteria must be documented and approved in `docs/Quality-Gates.md`.

## Day 3-4: Data and Contracts
- Finalize data model entities.
- Finalize API contract.
- Finalize agent I/O contracts.

## Day 5-6: UX Flows
- Map end-to-end user flow screens.
- Define review and approval interactions.
- Define agent trace panel requirements.
- Day 5 progress: initial UX console implemented and documented in `docs/UX-Flows-Day5.md`.
- Day 6 progress: migrated UX to Next.js `frontend/app/page.tsx`, componentized UI, and added patch/export/feedback actions in `docs/UX-Flows-Day6.md`.

## Day 7-8: Export Logic Design
- Define export package builders.
- Define per-platform validation checks.
- Define versioning behavior.
- Define `docker-compose.prod.yml` for API + worker + PostgreSQL deployment.
- Completion notes:
- Export endpoint now enforces status + platform + execution-mode checks before export.
- Export endpoint is idempotent for unchanged inputs (returns existing export/version).
- Successful export transitions item from `approved` to `ready_to_post`.
- Production compose file added at repository root: `docker-compose.prod.yml`.

## Day 9-10: Feedback Loop Design
- Define feedback form fields and storage.
- Define prompt/rule update mechanism.
- Define weekly improvement process.
- Completion notes:
- Added weekly optimization endpoint: `POST /workspaces/{workspaceId}/feedback/weekly-optimization`.
- Endpoint aggregates ratings/metrics and derives recommendation rules.
- Result is persisted as workspace knowledge (`source=feedback_loop_v1`) for next planning cycle.

## Day 11-12: Demo Assembly
- Prepare demo workspace and sample briefs.
- Prepare expected outputs for each package type.
- Prepare fallback demo artifacts.
- Validate deployment on Docker host VM (EC2) using compose.
- Completion notes:
- Added deterministic seed script: `backend/scripts/seed_demo_data.py`.
- Added scripted demo API flow: `demo/run_demo_flow.ps1`.
- Added fallback export artifacts: `demo/fallback/*.json`.
- Added operator runbook: `docs/Demo-Runbook.md`.

## Day 13: Dry Run
- Run full 7-minute demo twice.
- Time every step.
- Fix narrative gaps.
- Completion notes:
- Executed two scripted demo runs with per-step timing output.
- Logged timing results and narrative fixes in `docs/Dry-Run-Day13.md`.

## Day 14: Final Polish
- Freeze scope.
- Update pitch and slides.
- Final QA checklist and handoff notes.
- Finalize PostgreSQL backup/restore runbook for Dockerized database.

## Weekly Milestones
- M1: Clear contracts and model.
- M2: End-to-end generation flow defined.
- M3: Export and feedback loop defined.
- M4: Demo-ready story with measurable value.
