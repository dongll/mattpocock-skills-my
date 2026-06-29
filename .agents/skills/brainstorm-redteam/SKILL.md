---
name: brainstorm-redteam
description: Use when the user explicitly asks to brainstorm, open up options, find blind spots, or think from multiple angles before deciding; may add red-team review when a real independent review context is available and allowed.
---

# Brainstorm Redteam

Do not use this skill for simple factual questions, ordinary code review, direct execution tasks, or cases where the user clearly wants a short answer.

## Steps

1. Anchor the problem.

   Restate the user's root goal in one sentence. Name the key constraints, success criteria, and expected output type: options, decision, plan, question list, framework, or next experiment.

   If no usable anchor can be formed, ask one necessary clarifying question. If a reasonable assumption is enough, state the assumption and continue.

   Completion criterion: later ideas can be judged as on-target or off-target against this anchor.

2. Go wide-angle.

   Generate problem-specific angles first, then use the lens bank only to check for missed angles. The lens bank is not a fixed process and does not need to be covered item by item.

   Keep a small set of angles that genuinely change the candidate set, evaluation criteria, or risk picture. Usually keep 3-6 angles, with 8 as a maximum. Do not keep similar or low-impact angles just to satisfy a count.

   Optional lens bank:

   - Root goal and non-goals
   - Stakeholders, incentives, and constraints
   - Process, collaboration model, or execution path
   - Technical, tooling, or implementation choices
   - Data, evidence, and unknowns
   - Cost, time, and reversibility
   - Risks, failure modes, and edge cases
   - Short-term gain and long-term effects
   - Manual, lightweight, and automated paths
   - Counterintuitive but plausible options

   Completion criterion: at least one kept angle materially changes the candidate set, evaluation criteria, or risk picture. Otherwise, keep diverging or state that the problem does not need broad brainstorming.

3. Converge.

   Merge overlaps and remove ideas that are interesting but not useful. Based on the anchor, keep the smallest set of high-value output needed to move the user forward. Usually keep 2-4 items; expand to 5 only when the differences are real and important.

   For each kept item, state where it fits, why it matters, and the main cost or risk.

   Completion criterion: every kept item directly serves the anchor; weak, duplicate, and off-target items are removed.

4. Red-team the draft.

   Call the review independent red-team review only when the current environment has an actually callable independent execution context and current policy, user intent, content sensitivity, and cost all allow using it. An independent context can be a subagent, another model, or another genuinely separate reviewer.

   If no real independent context is available, do not simulate an outside reviewer. Run a same-model self-check, and when the user expects another AI review, state that this was not independent review.

   The reviewer finds problems only and does not rewrite the answer.

   Reviewer prompt:

   ```text
   Review this candidate answer.

   Use the most important criteria for this specific situation, but do not output a criteria list. Return only the highest-value problems.

   Default concerns:
   - drift from the user's root goal
   - missing important angles
   - weak assumptions
   - low-value or distracting content
   - likely follow-up questions left unanswered

   Return 2-4 highest-value findings. If there are no high-value findings, say so directly and do not invent issues.
   Return up to 5 findings only when there are severe problems.
   Do not rewrite the answer.
   ```

   If red-team review finds high-value issues, revise the draft and run at most one re-review. Re-review only checks whether the previous high-value issues were resolved and whether the revision introduced a new severe issue.

   Do not run an infinite review loop. Stop when re-review finds no high-value issue, only low-value or style-preference issues remain, one revise-and-review cycle has completed, or continued review would cost more than it is worth.

   Completion criterion: high-value review findings are reflected in the final answer, or rejected for a clear reason; after re-review, no unresolved high-value issue remains, or a stop condition has been reached.

5. Answer the user.

   Do not show the full brainstorming process or draft reasoning. You may show a compressed angle map when it helps the user see how the thinking opened up.

   Lead with the recommendation, decision frame, or strongest answer. Then give the key reasons and tradeoffs.

   If the user is likely to misunderstand, question, or need judgment on a point, explain 1-3 such points in advance. Skip this when there is no likely confusion.

   Avoid standalone generic advice such as "consider comprehensively", "keep quality high", or "watch for risks" unless it is tied to a concrete judgment or action.

   Completion criterion: the final answer is shorter than the exploration, and every major paragraph traces back to the anchor, a wide-angle finding, convergence, or red-team review.
