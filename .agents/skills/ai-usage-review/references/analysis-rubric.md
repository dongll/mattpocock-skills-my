# Analysis Rubric

Use evidence from sanitized parsed logs. Prefer specific counts, session IDs, filenames, command names, and short sanitized excerpts.

## Task Types

- requirements analysis
- PRD or documentation
- code understanding
- feature development
- bug fix
- error diagnosis
- test generation
- test repair
- refactoring
- code review
- UI/page design
- API integration
- skill design
- script/tool development
- project environment setup
- conversation review
- learning/advice

## Outcome Labels

- Completed: clear deliverable and stated goal achieved.
- Partially completed: useful analysis, plan, or partial change remains unfinished.
- Not completed: no effective result.
- Stopped after drift: AI misunderstood or expanded in the wrong direction and the task stopped.
- Handed to human: AI could not continue and human work is required.
- Discussion only: no execution, only explanation, advice, or thinking.

Do not infer production success, long-term adoption, real time saved, or user satisfaction from logs alone.

## Inefficiency Signals

- high turn count
- repeated user explanation
- repeated user correction
- multiple rewrites of the same plan
- repeated edits to the same file
- repeated failed commands
- tests fail and the session stops
- user says the AI misunderstood, over-expanded, missed something, or changed the wrong scope

Common correction phrases include: "not what I meant", "you misunderstood", "do not expand", "only change frontend", "do not change backend", "start over", "this is wrong", "you missed", "you did too much", and equivalent Chinese phrases.

## Misunderstanding Types

- task goal
- business concept
- requirement boundary
- missing constraint
- wrong output format
- wrong file location
- wrong code logic
- wrong environment assumption
- wrong test command assumption
- over-design
- invented nonexistent feature
- ignored user-provided information
- confused analysis with execution
- ignored "do not do" constraints

## Workflow Closure

Check whether the session contains:

1. clear goal
2. context reading
3. understanding restatement
4. plan
5. user confirmation when needed
6. execution or deliverable
7. test/build/lint/manual verification
8. failure repair
9. summary
10. risk note
11. next action

Classify maturity as low, medium, or high based on closure completeness and stability across task types.

## Verification Labels

- Complete verification: tests or checks fail, are fixed, and pass after rerun.
- Partial verification: some tests/checks or manual checks are done.
- Not verified: code or config changed without test result or manual checklist.
- Cannot verify: environment prevents execution, but a manual checklist is provided.
- Verification failed and stopped: checks fail and the session ends.

## Skill Candidate Criteria

Recommend a skill or template when a scenario is repeated, has stable steps, similar inputs, similar outputs, repeated user constraints, reusable successful prompts, or repeated failures preventable by a fixed workflow.

For every skill candidate include:

- skill name
- trigger scenario
- input requirements
- execution steps
- output format
- checks
- risks
- example prompt
- priority

## Evidence Chain

Use this structure for important conclusions:

```text
Phenomenon -> Evidence -> Judgment -> Impact -> Recommendation -> Action
```
