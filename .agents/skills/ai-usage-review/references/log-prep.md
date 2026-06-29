# Log Preparation

## Source Selection

Accept sources in this order:

1. Explicit log file paths.
2. Explicit log directories.
3. `session_id`.
4. Recent `N` sessions inside a provided directory.
5. Date range inside a provided directory.
6. Optional keyword filters inside a provided directory.

Do not scan the whole machine, user home directory, or unrelated project folders by default. If the user asks for "recent sessions" without a source directory, ask for the log directory or tool export location.

## Supported First-Pass Sources

Prioritize Codex and Claude Code logs. Also support generic JSON, JSONL, Markdown, plain-text, and exported conversation summaries.

Treat Cursor, Windsurf, ZCode, and other tools as generic logs unless their format is known in the current workspace. If parsing confidence is low, still produce sanitized file-level chunks and mark the parser confidence as low.

## Single-Session Targeting

A single session can be specified by:

- one explicit file
- `session_id`
- `recent 1`
- a date range that resolves to one session
- the visible current conversation, when no local log exists

If the user refers to the current conversation, say whether the review has full tool/file evidence or only visible transcript evidence.

## Redaction Requirements

Redact before using log content in analysis. Detect and replace:

- API keys, access tokens, refresh tokens, cookies, sessions, JWTs, secrets, and passwords
- database connection strings, private keys, certificates, and credentials
- internal IPs, server addresses, and internal URLs
- customer names, real user data, order data, phone numbers, emails, and identity numbers
- complete local paths

Reports may include sensitive type, count, and approximate source location. They must not include full secret values or private raw records.

## Preparation Script

Use the bundled script for raw logs:

```bash
python <skill-dir>/scripts/prepare_ai_logs.py --input <file-or-dir> --out .scratch/ai-usage-review/<run-id>
```

Useful options:

```bash
--tool auto|codex|claude-code|generic
--mode batch|single
--session-id <id>
--recent <n>
--date-from YYYY-MM-DD
--date-to YYYY-MM-DD
--keyword <text>
```

Expected output:

- `sanitized/sanitized_events.jsonl`
- `parsed/sessions.json`
- `parsed/session_summaries.md`
- `redaction_report.json`
- `reports/` directory for the final review

Use `session_summaries.md` and `sessions.json` as the primary analysis inputs.
