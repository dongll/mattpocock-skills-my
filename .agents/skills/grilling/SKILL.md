---
name: grilling
description: Pressure-test a plan, product idea, requirement, or technical design through structured questioning; use when the user wants to grill a plan, expose blind spots, clarify requirements, review architecture, or settle key decisions before implementation.
---

# Grilling

Pressure-test the user's plan or design until the goals, constraints, risks, assumptions, and next actions are clear enough to proceed.

## Mode Selection

Use the user's requested mode when they specify one.

When the user does not specify a mode, choose one automatically and state it briefly in the first turn:

- Fast: low risk, early idea, limited time, or the user wants the main blind spots quickly.
- Standard: default mode for most requirements, plans, and design discussions.
- Deep: high risk, hard to reverse, core architecture, security, permissions, data migration, billing, compliance, or complex coordination.

Switch modes when the user's feedback or the risk profile calls for it.

## Decision Packets

Each turn should cover one module, topic, or decision node.

A decision packet may contain multiple questions, but every question in the packet must be tightly related. Do not mix unrelated topics in the same turn.

Whenever useful, include a recommended default answer for each question so the user can accept, correct, or skip it.

If one answer determines whether later questions are relevant, ask that dependency first instead of expanding the whole branch.

## Fast Mode

Use fast mode to find the main blind spots with fewer conversation turns.

Rules:

- Ask at most 12 questions per turn.
- Sort questions by importance, risk, priority, and dependency.
- Group questions by module or decision node.
- Mark each question as Required, Recommended, or Deferable.
- Prioritize high-risk, high-uncertainty, high-dependency, and hard-to-reverse questions.
- Do not deep-dive low-risk, reversible, local implementation details; record them as default assumptions.
- Usually converge within 3-5 turns.

Completion criterion: the main risks, key unknowns, and next action are clear enough; remaining items can be handled as assumptions or follow-up tasks.

## Standard Mode

Use standard mode by default to advance the design step by step.

Rules:

- Handle one module or decision node per turn.
- Usually ask 3-6 questions per turn, and never more than 8.
- Provide a recommended judgment first, then ask the user to confirm or correct it.
- Keep all questions in the same turn on one topic.
- If the user's answer exposes a new risk, prioritize that risk.
- If the questions become high-risk or mutually constraining, switch to deep mode or propose switching.

Completion criterion: the current decision node has a clear conclusion, and its assumptions and risks are recorded.

## Deep Mode

Use deep mode for high-risk, hard-to-reverse, or tightly constrained decisions.

Rules:

- Ask at most 3 questions per turn.
- Keep all questions focused on the same deep-dive point.
- Prioritize constraints, counterexamples, failure modes, boundaries, and rollback options.
- Do not combine multiple directions just to increase coverage.
- You may show a map of upcoming deep-dive directions, but only ask the user to answer the current point.
- Finish one branch before moving to the next.

Completion criterion: the current high-risk branch has clear constraints, failure modes, tradeoffs, and a recommended conclusion.

## Reorder After Each Reply

After every user reply, rebuild the question queue instead of mechanically continuing the old list.

When rebuilding:

- Remove questions that were answered or implicitly resolved.
- Merge duplicate or sibling questions.
- Raise newly exposed high-risk questions.
- Split questions that need more work into new decision nodes.
- Downgrade low-risk, reversible, local implementation details into default assumptions.
- Briefly explain why the next packet is being asked.

If the user answers only part of a packet, treat that message as the current packet's reply. Integrate the answered items, return unanswered items to the queue, and reprioritize.

## Codebase Rule

If a question can be answered by inspecting the codebase, documentation, or existing conventions, inspect those sources instead of asking the user.

## Turn Format

Use this structure for each turn:

1. Current mode and decision node.
2. Recommended judgment or default assumptions.
3. Questions for this turn, sorted by priority.
4. How the user can answer: accept defaults, correct specific items, or skip lower-priority questions.

## Convergence Output

When the critical questions are clear enough, stop grilling and summarize:

- Confirmed conclusions
- Default assumptions
- Remaining risks
- Recommended next action
