# Report Formats

## Default Batch Report

Use this format unless the user asks for the full report:

```text
# Personal AI Usage Review

## 1. Executive Summary
Overall state, strongest advantage, biggest weakness, highest-priority action.

## 2. Highest-Signal Findings
For each finding: phenomenon -> evidence -> judgment -> impact -> recommendation -> action.

## 3. Failure, Rework, and High-Turn Sessions
List the most important sessions and their likely causes.

## 4. AI Misunderstandings and Missing Context
Summarize repeated misunderstanding types and missing user inputs.

## 5. Verification Closure
Explain whether code/config changes were tested, built, linted, or manually checked.

## 6. Reusable Success Patterns
Identify successful sessions, prompts, context patterns, and workflow steps worth reusing.

## 7. Skill and Template Opportunities
List skill candidates with trigger, steps, output, checks, and priority.

## 8. Security and Privacy
Summarize sensitive information by type, count, and location summary.

## 9. Action Plan
Prioritized actions with scenario, timing, execution method, and owner.
```

## Single-Session Report

```text
# AI Session Review

## Goal and Result
What the user asked for and what was completed.

## Evidence
Key sanitized transcript/tool evidence.

## Friction
Misunderstandings, rework, missing context, or tool failures.

## Verification
Tests/checks run, result, or manual checklist gap.

## Reusable Pattern
Useful prompt, workflow, output, or context pattern.

## Skill Candidate
Whether this should become or update a skill/template.

## Next Action
One or more concrete follow-up actions.
```

## Action Item Format

```text
Problem source:
Evidence:
Impact:
Recommended action:
Applicable scenarios:
Execution method:
Priority: High / Medium / Low
```

## Full Report

Use only when explicitly requested:

```text
# Personal AI Usage Review

## 1. Overview Conclusion
## 2. Task Type Grouping and Diagnosis
## 3. Outcome Analysis
## 4. Failure, Rework, and High-Turn Analysis
## 5. AI Misunderstanding Analysis
## 6. Workflow Closure Analysis
## 7. Prompt and Context Quality
## 8. Quality Verification
## 9. Tool Behavior
## 10. Deliverable Capture
## 11. Successful Session Reuse
## 12. Skill Opportunity Analysis
## 13. Project AI-Friendliness
## 14. Security and Privacy
## 15. Strengths
## 16. Weaknesses
## 17. Action Recommendations
```
