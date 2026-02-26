# Day 5 UX Flows

## Status
- Implemented initial frontend UX console in `frontend/app/page.tsx`.
- Frontend framework is ReactJS (`react` + `react-dom`) using Next.js App Router.
- Connected to backend API routes with workspace-scoped header `X-Workspace-Id`.

## Screen Flow
1. Workspace creation
- Inputs: name, industry, timezone.
- Action: `POST /api/v1/workspaces`.

2. Campaign brief creation
- Inputs: title, goal, audience, offer, tone, cta.
- Action: `POST /api/v1/workspaces/{workspaceId}/campaign-briefs`.

3. Content plan generation
- Inputs: week_start, targets, execution_mode.
- Action: `POST /api/v1/workspaces/{workspaceId}/content-plans`.
- Follow-up: `GET /api/v1/workspaces/{workspaceId}/content-plans/{planId}`.

4. Review transitions
- Submit review: `POST /content-items/{itemId}/submit-review`
- Approve: `POST /content-items/{itemId}/approve`
- Reject: `POST /content-items/{itemId}/reject`

5. Agent trace panel
- Action: `GET /content-items/{itemId}/agent-runs`
- Displays agent name, reasoning summary, and output snapshot.

## Interaction Rules Implemented
- Workspace-scoped requests include `X-Workspace-Id`.
- Transition controls follow documented state machine.
- API errors are surfaced to user in UI.

## Closure Note
- Day 5 follow-up tasks were completed on Day 6.
- See `docs/UX-Flows-Day6.md` for componentization and added item actions.
