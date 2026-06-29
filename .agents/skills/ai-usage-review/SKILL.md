---
name: ai-usage-review
description: Review personal AI tool usage from local raw logs or sanitized summaries. Use when Codex needs to read, redact, parse, and analyze Codex/Claude Code or generic AI coding-tool sessions for batch or single-session retrospectives, failure/rework diagnosis, prompt quality, verification gaps, security risks, and skill/template opportunities.
---

# AI Usage Review

## Overview

Use this skill to turn local AI tool logs into a high-signal personal retrospective. The workflow covers local log reading, redaction, parsing, evidence-based analysis, and reusable action or skill recommendations.

## Modes

- Use **batch review** by default for a period, project, directory, or set of sessions.
- Use **single-session review** when the user provides one file, one `session_id`, `recent 1`, or asks to review the current/last AI session.
- If the user asks for the current conversation but no log is available, review only the visible transcript and say that tool/file evidence is incomplete.

## Workflow

1. Resolve scope before processing logs.
   - Accept explicit files/directories, `session_id`, recent `N`, date range, or optional keyword filters.
   - Do not search the whole machine or home directory by default. Ask for a source path when none is available.
2. Create a run directory under `.scratch/ai-usage-review/<run-id>/`.
3. If the input is raw logs, read `references/log-prep.md`, then run `scripts/prepare_ai_logs.py` to produce sanitized and parsed artifacts locally.
4. Use sanitized parsed outputs for analysis. Return to raw logs only for local parsing/debugging, never to quote sensitive raw content.
5. Before judging quality, read `references/analysis-rubric.md`.
6. Produce the default high-signal report unless the user explicitly asks for the full report. Use `references/report-formats.md`.
7. Save reports under the run directory and summarize the important conclusions in the final response with paths to the artifacts.

## Safety Rules

- Treat raw logs as sensitive by default.
- Redact before placing log content into the conversation or final report.
- Report sensitive findings by type, count, and location summary; do not expose full secrets or private data.
- Do not claim time saved, production impact, long-term reuse, or user satisfaction from logs alone.

## Default Analysis Focus

Prioritize:

- failed, partial, high-rework, high-turn, or user-corrected sessions
- AI misunderstandings and missing user context
- code changes without test, build, lint, or manual verification
- successful sessions with reusable patterns
- repeated scenarios suitable for skills, templates, or project docs
- project AI-friendliness and security/privacy risks

Use the evidence chain: phenomenon -> evidence -> judgment -> impact -> recommendation -> action.

## Resources

- `scripts/prepare_ai_logs.py`: local raw-log reader, redactor, and generic parser for Codex, Claude Code, JSON/JSONL, Markdown, and plain-text logs.
- `references/log-prep.md`: source selection, session targeting, redaction, and parser rules.
- `references/analysis-rubric.md`: task taxonomy, outcome labels, failure/rework signals, verification labels, and skill-candidate criteria.
- `references/report-formats.md`: batch report, single-session report, action-item, and full-report formats.
