---
name: requirements-analysis
description: Requirements analysis only: clarify feature ideas through follow-up questions, then stop with acceptance criteria and handoff options before PRD writing, skill creation, or implementation.
disable-model-invocation: true
---

# Requirements Analysis

Use this to analyze a feature idea until the requirement is clear enough to summarize with acceptance criteria and hand to the next step. Stop before downstream work.

## Rules

- Use `/grilling` as the questioning style while the requirement is unclear; keep the questions inside the requirements boundary.
- Ask a small number of high-value questions. Ask complex decisions one at a time; combine lightweight clarifications when they share a theme. Include your recommended answer when helpful.
- Inspect relevant docs or code before asking about things the repo can answer. Reading is allowed; creating, editing, deleting, scaffolding, staging, or committing files is not.
- For complex business requirements, establish the requirement skeleton before questioning: products, states, data sources, hard constraints, and pages/flows. Completion criterion: be able to state what the system creates, what it uses as evidence, who confirms it, what limits it must obey, and where the user operates it.
- Keep the conversation adaptive; do not run a fixed checklist.
- Use `/domain-modeling` only after durable domain language or a decision worth recording has been confirmed; otherwise do not write persistent docs.

## Implementation Gate

- Treat "use the recommended answer", "sounds good", "yes", and similar acceptance as confirmation of requirement defaults, not permission to implement.
- Do not start PRD writing, skill creation, prototyping, issue breakdown, implementation, test planning, or any file-changing workflow while this skill is active.
- If the user asks about creating a skill, feature, document, prototype, issue, or code change, analyze the requirement for that thing and list the appropriate downstream skill or action as the recommended next step.
- Open the gate only when the user explicitly asks to implement, create, update, write files, or make changes after the requirement summary is complete.

## Boundary

Focus on the requirement: problem, users, scenario, scope, business rules, edge cases, acceptance criteria, and open questions.

Treat later phases such as PRD writing, prototyping, design, implementation, issue breakdown, and detailed test planning as handoff options.

## Finish

End with a short summary:

- Confirmed requirement
- Out of scope
- Acceptance criteria, if they clarify the requirement
- Open questions
- Recommended next step

After this summary, stop and wait. The run is complete only when the five-part summary is present and no downstream/file-changing action has been taken.
