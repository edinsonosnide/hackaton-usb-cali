# Risk Register

## 1) Product Risks
1. Overengineered agent orchestration.
- Impact: High
- Likelihood: High
- Mitigation: keep orchestrator + 2 specialists in MVP.

2. Generic/off-brand outputs.
- Impact: High
- Likelihood: Medium
- Mitigation: enforce brand profile constraints and approval gate.

3. Weak format decisions.
- Impact: High
- Likelihood: Medium
- Mitigation: dedicated Format Planner and platform rules.

## 2) Delivery Risks
1. Scope creep.
- Impact: High
- Likelihood: High
- Mitigation: freeze out-of-scope list and weekly scope review.

2. Demo instability.
- Impact: High
- Likelihood: Medium
- Mitigation: prepare fallback artifacts and screenshots.

3. Time compression.
- Impact: Medium
- Likelihood: High
- Mitigation: prioritize docs/contracts and core happy path first.

4. Dockerized PostgreSQL operational load in deployment.
- Impact: High
- Likelihood: Medium
- Mitigation: define backup schedule (`pg_dump`), restore drill, disk monitoring, and upgrade checklist.

## 3) Adoption Risks
1. Users may prefer simple tools.
- Impact: Medium
- Likelihood: Medium
- Mitigation: emphasize explainability and production-ready guides.

2. Value unclear versus existing platforms.
- Impact: High
- Likelihood: Medium
- Mitigation: quantify time savings and show unique dual output mode.
