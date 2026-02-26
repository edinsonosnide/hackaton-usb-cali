# Workflow and States

## 1) Content Item Lifecycle
1. `draft`
2. `in_review`
3. `approved`
4. `ready_to_post`
5. `rejected`

## 2) Allowed Transitions
- `draft` -> `in_review`
- `in_review` -> `approved`
- `in_review` -> `rejected`
- `approved` -> `ready_to_post`
- `rejected` -> `draft`
- `rejected` -> `in_review` (after revision and resubmission)

## 3) Transition Rules
- Move to `in_review` only after required agent outputs exist.
- Move to `approved` only by a human reviewer.
- Move to `ready_to_post` only after export package passes checklist.
- In MVP, this transition is triggered by successful `POST /exports` for an `approved` item.
- Rejected items must include rejection reason.

## 4) Workflow Run Lifecycle
- `queued`
- `running`
- `completed`
- `failed`
- `cancelled`

## 5) Required Metadata per Transition
- `actor` (user id or system)
- `timestamp`
- `reason` (optional except rejection)
- `diff_summary` (what changed)

## 6) Idempotency Rules
- A repeated approval request should not duplicate transitions.
- Repeated export request with same inputs returns same version if no edits occurred.

## 7) Audit Events
Minimum events:
- `content_item_created`
- `agent_run_started`
- `agent_run_completed`
- `human_override_applied`
- `content_item_approved`
- `export_generated`
- `feedback_recorded`
- `weekly_optimization_generated`

## 8) Weekly Feedback Loop (Day 9-10)
1. Collect feedback entries for a selected date window.
2. Aggregate rating distribution and numeric metric averages.
3. Derive recommendation rules from recurring feedback patterns.
4. Persist optimization note in workspace knowledge base.
5. Apply these rules to next week's planning prompts and review checklist.
