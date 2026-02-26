# Day 13 Dry Run Report

## 1) Objective
- Run full demo flow twice.
- Time each step.
- Identify narrative gaps and define fixes for Day 14 polish.

## 2) Runs Executed (2026-02-26)
- Command used:
```powershell
powershell -ExecutionPolicy Bypass -File .\demo\run_demo_flow.ps1
```

## 3) Technical Timing Results (Scripted API Flow)

Run 1 totals:
- Total technical flow: `0.85s`
- `create_workspace`: `0.24s`
- `upsert_brand_profile`: `0.03s`
- `create_campaign_brief`: `0.02s`
- `create_content_plan`: `0.04s`
- `fetch_content_plan`: `0.02s`
- `normalize_items_for_demo`: `0.08s`
- `submit_and_approve_items`: `0.15s`
- `export_items`: `0.17s`
- `record_feedback`: `0.08s`
- `build_weekly_optimization`: `0.02s`

Run 2 totals:
- Total technical flow: `0.74s`
- `create_workspace`: `0.19s`
- `upsert_brand_profile`: `0.02s`
- `create_campaign_brief`: `0.02s`
- `create_content_plan`: `0.05s`
- `fetch_content_plan`: `0.02s`
- `normalize_items_for_demo`: `0.07s`
- `submit_and_approve_items`: `0.13s`
- `export_items`: `0.13s`
- `record_feedback`: `0.08s`
- `build_weekly_optimization`: `0.03s`

Average technical flow time:
- `0.80s`

## 4) Interpretation
- Backend/API execution is fast and stable.
- Real 7-minute demo time is dominated by narration, UI switching, and explanation, not API latency.
- We can safely pace the story without waiting on backend operations.

## 5) Narrative Gaps Found
- Gap 1: Transition from "content generation" to "business impact" is abrupt.
- Gap 2: Feedback loop value is not explicit unless we show weekly optimization note clearly.
- Gap 3: Differentiation vs existing tools is easy to skip under time pressure.

## 6) Fixes Applied/Locked for Day 14
- Fix 1: Add explicit bridge line before impact section:
  - "Now that the draft is exported, this is where we close the loop with real results."
- Fix 2: Always show weekly optimization output after feedback submission.
- Fix 3: Reserve one short slide/statement for differentiation:
  - explainable agents + dual output mode + workspace-isolated learning.

## 7) Final Rehearsal Guidance
- Keep demo at `6:30` to leave `0:30` buffer.
- If UI issue occurs, switch immediately to:
  - `docs/Demo-Runbook.md`
  - `demo/fallback/*.json`
