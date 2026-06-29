#!/usr/bin/env python3
"""Prepare local AI tool logs for ai-usage-review.

The script reads local log files, redacts sensitive values, extracts generic
conversation/tool events, groups them into sessions, and writes analysis-ready
artifacts. It intentionally uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, time
from pathlib import Path
from typing import Any


LOG_EXTENSIONS = {
    ".json",
    ".jsonl",
    ".log",
    ".md",
    ".markdown",
    ".txt",
}

ROLE_MARKER = re.compile(
    r"^\s*(user|assistant|system|tool|human|ai|用户|助手|系统|工具)\s*[:：]\s*(.*)$",
    re.IGNORECASE,
)

SESSION_KEYS = (
    "session_id",
    "sessionId",
    "conversation_id",
    "conversationId",
    "thread_id",
    "threadId",
)
TIME_KEYS = ("timestamp", "created_at", "createdAt", "time", "date", "ts")
ROLE_KEYS = ("role", "speaker", "author", "from")
TEXT_KEYS = (
    "content",
    "text",
    "message",
    "prompt",
    "response",
    "output",
    "input",
    "summary",
)
COMMAND_KEYS = ("command", "cmd", "shell_command")
TOOL_KEYS = ("tool_name", "toolName", "tool", "name")

CORRECTION_SIGNALS = (
    "not what i meant",
    "you misunderstood",
    "do not expand",
    "don't expand",
    "only change frontend",
    "do not change backend",
    "start over",
    "this is wrong",
    "you missed",
    "you did too much",
    "不是这个意思",
    "你理解错了",
    "不要发散",
    "只改前端",
    "不要改后端",
    "重新来",
    "这个不对",
    "你漏了",
    "你多做了",
)

TEST_COMMANDS = re.compile(
    r"\b(npm|pnpm|yarn)\s+(run\s+)?test\b|"
    r"\b(pytest|mvn\s+test|gradle\s+test|go\s+test|cargo\s+test|vitest|jest)\b",
    re.IGNORECASE,
)
BUILD_COMMANDS = re.compile(
    r"\b(npm|pnpm|yarn)\s+(run\s+)?build\b|"
    r"\b(mvn\s+package|gradle\s+build|go\s+build|cargo\s+build)\b",
    re.IGNORECASE,
)
LINT_COMMANDS = re.compile(
    r"\b(npm|pnpm|yarn)\s+(run\s+)?lint\b|"
    r"\b(eslint|ruff|flake8|pylint|golangci-lint)\b",
    re.IGNORECASE,
)
ERROR_SIGNALS = re.compile(
    r"\b(error|failed|failure|exception|traceback)\b|错误|失败|异常",
    re.IGNORECASE,
)


def stable_id(value: str, prefix: str = "session") -> str:
    digest = hashlib.sha1(value.encode("utf-8", errors="ignore")).hexdigest()[:12]
    return f"{prefix}-{digest}"


def now_run_id() -> str:
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def read_text(path: Path) -> str:
    data = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def clip(value: str, max_chars: int) -> str:
    if len(value) <= max_chars:
        return value
    return value[:max_chars] + f"\n[TRUNCATED {len(value) - max_chars} CHARS]"


class Redactor:
    def __init__(self) -> None:
        self.counts: Counter[str] = Counter()

    def _replace(self, pattern: re.Pattern[str], label: str, text: str) -> str:
        def repl(match: re.Match[str]) -> str:
            self.counts[label] += 1
            return f"[{label.upper()}]"

        return pattern.sub(repl, text)

    def redact_text(self, text: str) -> str:
        if not text:
            return text

        text = self._replace(
            re.compile(
                r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----",
                re.MULTILINE,
            ),
            "private_key",
            text,
        )
        text = self._replace(
            re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
            "jwt",
            text,
        )
        text = self._replace(
            re.compile(
                r"(?i)\b(mysql|postgresql|postgres|mongodb|redis|sqlserver)://[^\s\"'<>]+"
            ),
            "db_connection",
            text,
        )
        text = self._replace(
            re.compile(
                r"(?i)\bhttps?://(?:localhost|127\.0\.0\.1|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|"
                r"192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3})[^\s\"'<>]*"
            ),
            "internal_url",
            text,
        )
        text = self._replace(
            re.compile(
                r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|"
                r"172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3})\b"
            ),
            "internal_ip",
            text,
        )
        text = self._replace(
            re.compile(
                r"(?i)([\"']?(?:api[_-]?key|access[_-]?token|refresh[_-]?token|secret|password|passwd|pwd|cookie)[\"']?\s*[:=]\s*[\"'])[^\"'\s,;]+([\"'])"
            ),
            "secret",
            text,
        )
        text = self._replace(
            re.compile(r"(?i)\b(?:sk|pk|ghp|github_pat|xoxb|xoxp|AKIA)[A-Za-z0-9_\-]{16,}\b"),
            "token",
            text,
        )
        text = self._replace(
            re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
            "email",
            text,
        )
        text = self._replace(
            re.compile(r"(?<!\d)(?:\+?86[- ]?)?1[3-9]\d{9}(?!\d)"),
            "phone",
            text,
        )
        text = self._replace(
            re.compile(r"\b\d{17}[\dXx]\b"),
            "identity_number",
            text,
        )

        text = self._redact_windows_paths(text)
        text = self._redact_unix_paths(text)
        return text

    def _redact_windows_paths(self, text: str) -> str:
        pattern = re.compile(r"\b[A-Za-z]:\\[^\r\n\"'<>|]+")

        def repl(match: re.Match[str]) -> str:
            self.counts["local_path"] += 1
            raw = match.group(0).rstrip("\\/")
            name = raw.replace("\\", "/").split("/")[-1] or "path"
            return f"[LOCAL_PATH]/{name}"

        return pattern.sub(repl, text)

    def _redact_unix_paths(self, text: str) -> str:
        pattern = re.compile(r"(?<!:)\/(?:Users|home|var|opt|srv|tmp)\/[^\s\"'<>]+")

        def repl(match: re.Match[str]) -> str:
            self.counts["local_path"] += 1
            raw = match.group(0).rstrip("/")
            name = raw.split("/")[-1] or "path"
            return f"[LOCAL_PATH]/{name}"

        return pattern.sub(repl, text)


def candidate_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        path = Path(raw).expanduser()
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            for child in path.rglob("*"):
                if child.is_file() and child.suffix.lower() in LOG_EXTENSIONS:
                    files.append(child)
        else:
            print(f"[WARN] input does not exist: {raw}", file=sys.stderr)
    return sorted(set(files))


def first_value(data: dict[str, Any], keys: tuple[str, ...]) -> Any:
    for key in keys:
        if key in data and data[key] not in (None, ""):
            return data[key]
    return None


def normalize_role(value: Any) -> str:
    if value is None:
        return "unknown"
    text = str(value).strip().lower()
    mapping = {
        "human": "user",
        "用户": "user",
        "assistant": "assistant",
        "ai": "assistant",
        "助手": "assistant",
        "system": "system",
        "系统": "system",
        "tool": "tool",
        "工具": "tool",
    }
    if text in mapping:
        return mapping[text]
    if "user" in text or "human" in text:
        return "user"
    if "assistant" in text or "agent" in text or text == "ai":
        return "assistant"
    if "tool" in text or "command" in text:
        return "tool"
    if "system" in text:
        return "system"
    return "unknown"


def stringify_content(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float, bool)):
        return str(value)
    if isinstance(value, list):
        parts = [stringify_content(item) for item in value]
        return "\n".join(part for part in parts if part)
    if isinstance(value, dict):
        for key in TEXT_KEYS:
            if key in value:
                nested = stringify_content(value[key])
                if nested:
                    return nested
        if value.get("type") == "text" and "text" in value:
            return stringify_content(value["text"])
        return ""
    return str(value)


def extract_text(data: dict[str, Any]) -> str:
    for key in TEXT_KEYS:
        if key in data:
            text = stringify_content(data[key])
            if text:
                return text
    return ""


def infer_event_type(data: dict[str, Any], text: str) -> str:
    lower_keys = " ".join(str(key).lower() for key in data.keys())
    lower_text = text.lower()
    tool = str(first_value(data, TOOL_KEYS) or "").lower()
    if any(key in data for key in COMMAND_KEYS):
        return "command"
    if "write" in tool or "edit" in tool or "patch" in tool or "file_write" in lower_keys:
        return "file_write"
    if "read" in tool or "search" in tool or "file_read" in lower_keys:
        return "file_read"
    if tool or "tool" in lower_keys:
        return "tool_call"
    if "command" in lower_text or "powershell" in lower_text or "bash" in lower_text:
        return "command"
    return "message"


def parse_jsonl(text: str) -> list[Any] | None:
    rows = []
    failures = 0
    nonempty = [line for line in text.splitlines() if line.strip()]
    if not nonempty:
        return None
    for line in nonempty:
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            failures += 1
    if rows and failures / max(len(nonempty), 1) <= 0.2:
        return rows
    return None


def parse_json_document(text: str) -> Any | None:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def extract_events_from_json(
    root: Any,
    source_file: Path,
    fallback_session: str,
    source_mtime: str,
    max_event_chars: int,
) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []

    def walk(node: Any, inherited_session: str | None, inherited_time: Any) -> None:
        if isinstance(node, list):
            for item in node:
                walk(item, inherited_session, inherited_time)
            return
        if not isinstance(node, dict):
            return

        session = first_value(node, SESSION_KEYS) or inherited_session or fallback_session
        timestamp = first_value(node, TIME_KEYS) or inherited_time
        role = normalize_role(first_value(node, ROLE_KEYS) or node.get("type") or node.get("kind"))
        text = extract_text(node)
        command = stringify_content(first_value(node, COMMAND_KEYS))
        tool_name = stringify_content(first_value(node, TOOL_KEYS))
        event_type = infer_event_type(node, text or command)

        should_emit = bool(
            text
            and (role != "unknown" or event_type != "message")
            or command
            or tool_name
            and event_type != "message"
        )
        if should_emit:
            events.append(
                {
                    "source_file": str(source_file),
                    "source_mtime": source_mtime,
                    "session_id": str(session),
                    "timestamp": stringify_content(timestamp),
                    "role": role,
                    "event_type": event_type,
                    "tool_name": tool_name,
                    "command": command,
                    "text": clip(text or command or tool_name, max_event_chars),
                    "parser_confidence": "structured",
                }
            )

        for value in node.values():
            if isinstance(value, (dict, list)):
                walk(value, str(session), timestamp)

    walk(root, None, None)
    return events


def extract_events_from_text(
    text: str,
    source_file: Path,
    fallback_session: str,
    source_mtime: str,
    max_event_chars: int,
) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    current_role: str | None = None
    current_lines: list[str] = []

    def flush() -> None:
        nonlocal current_role, current_lines
        if current_role and current_lines:
            body = "\n".join(current_lines).strip()
            if body:
                events.append(
                    {
                        "source_file": str(source_file),
                        "source_mtime": source_mtime,
                        "session_id": fallback_session,
                        "timestamp": "",
                        "role": normalize_role(current_role),
                        "event_type": "message",
                        "tool_name": "",
                        "command": "",
                        "text": clip(body, max_event_chars),
                        "parser_confidence": "text-markers",
                    }
                )
        current_role = None
        current_lines = []

    for line in text.splitlines():
        match = ROLE_MARKER.match(line)
        if match:
            flush()
            current_role = match.group(1)
            current_lines = [match.group(2)]
        elif current_role:
            current_lines.append(line)
    flush()

    if events:
        return events

    stripped = text.strip()
    if stripped:
        events.append(
            {
                "source_file": str(source_file),
                "source_mtime": source_mtime,
                "session_id": fallback_session,
                "timestamp": "",
                "role": "unknown",
                "event_type": "file_chunk",
                "tool_name": "",
                "command": "",
                "text": clip(stripped, max_event_chars),
                "parser_confidence": "file-chunk",
            }
        )
    return events


def parse_timestamp(value: Any) -> datetime | None:
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)):
        try:
            return datetime.fromtimestamp(float(value))
        except (OSError, ValueError):
            return None
    text = str(value).strip()
    if not text:
        return None
    if text.isdigit():
        try:
            number = int(text)
            if number > 10_000_000_000:
                number = number / 1000
            return datetime.fromtimestamp(number)
        except (OSError, ValueError):
            return None
    candidates = [
        text,
        text.replace("Z", "+00:00"),
        text.replace("/", "-"),
    ]
    for candidate in candidates:
        try:
            return datetime.fromisoformat(candidate).replace(tzinfo=None)
        except ValueError:
            continue
    return None


def parse_date(value: str | None, end_of_day: bool = False) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value)
        if len(value) == 10:
            return datetime.combine(parsed.date(), time.max if end_of_day else time.min)
        return parsed
    except ValueError:
        return None


def event_time(event: dict[str, Any]) -> datetime | None:
    return parse_timestamp(event.get("timestamp")) or parse_timestamp(event.get("source_mtime"))


def build_sessions(events: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        grouped[str(event["session_id"])].append(event)

    sessions: dict[str, dict[str, Any]] = {}
    for session_id, rows in grouped.items():
        role_counts = Counter(row.get("role", "unknown") for row in rows)
        event_counts = Counter(row.get("event_type", "message") for row in rows)
        text_blob = "\n".join(row.get("text", "") for row in rows)
        command_blob = "\n".join(
            row.get("command") or row.get("text", "") for row in rows if row.get("event_type") == "command"
        )
        times = [dt for dt in (event_time(row) for row in rows) if dt]
        user_text = "\n".join(row.get("text", "") for row in rows if row.get("role") == "user").lower()
        correction_count = sum(user_text.count(signal.lower()) for signal in CORRECTION_SIGNALS)

        sessions[session_id] = {
            "session_id": session_id,
            "source_files": sorted({row["source_file"] for row in rows}),
            "start_time": min(times).isoformat() if times else "",
            "end_time": max(times).isoformat() if times else "",
            "sort_time": (max(times).isoformat() if times else rows[0].get("source_mtime", "")),
            "message_count": len(rows),
            "role_counts": dict(role_counts),
            "event_counts": dict(event_counts),
            "tool_call_count": event_counts.get("tool_call", 0)
            + event_counts.get("file_read", 0)
            + event_counts.get("file_write", 0),
            "command_count": event_counts.get("command", 0),
            "test_command_count": len(TEST_COMMANDS.findall(command_blob or text_blob)),
            "build_command_count": len(BUILD_COMMANDS.findall(command_blob or text_blob)),
            "lint_command_count": len(LINT_COMMANDS.findall(command_blob or text_blob)),
            "error_count": len(ERROR_SIGNALS.findall(text_blob)),
            "correction_signal_count": correction_count,
            "parser_confidence": sorted({row.get("parser_confidence", "") for row in rows}),
            "first_user_messages": [
                clip(row.get("text", "").strip(), 600)
                for row in rows
                if row.get("role") == "user" and row.get("text", "").strip()
            ][:5],
            "first_assistant_messages": [
                clip(row.get("text", "").strip(), 600)
                for row in rows
                if row.get("role") == "assistant" and row.get("text", "").strip()
            ][:3],
        }
    return sessions


def select_sessions(
    sessions: dict[str, dict[str, Any]],
    args: argparse.Namespace,
) -> set[str]:
    selected = set(sessions.keys())

    if args.session_id:
        selected &= {
            session_id
            for session_id in sessions
            if args.session_id == session_id or args.session_id in session_id
        }

    date_from = parse_date(args.date_from)
    date_to = parse_date(args.date_to, end_of_day=True)
    if date_from or date_to:
        filtered = set()
        for session_id, session in sessions.items():
            candidates = [parse_timestamp(session.get("start_time")), parse_timestamp(session.get("end_time"))]
            candidates = [candidate for candidate in candidates if candidate]
            if not candidates:
                continue
            session_start = min(candidates)
            session_end = max(candidates)
            if date_from and session_end < date_from:
                continue
            if date_to and session_start > date_to:
                continue
            filtered.add(session_id)
        selected &= filtered

    if args.recent:
        ordered = sorted(
            selected,
            key=lambda session_id: sessions[session_id].get("sort_time", ""),
            reverse=True,
        )
        selected = set(ordered[: args.recent])

    return selected


def apply_keyword_filter(
    events: list[dict[str, Any]],
    session_ids: set[str],
    keywords: list[str] | None,
) -> set[str]:
    if not keywords:
        return session_ids
    lowered = [keyword.lower() for keyword in keywords]
    matched = set()
    for event in events:
        if event.get("session_id") not in session_ids:
            continue
        haystack = (
            f"{event.get('text', '')}\n{event.get('command', '')}\n"
            f"{event.get('tool_name', '')}\n{event.get('source_file', '')}"
        ).lower()
        if any(keyword in haystack for keyword in lowered):
            matched.add(str(event["session_id"]))
    return matched


def write_session_summaries(path: Path, sessions: dict[str, dict[str, Any]]) -> None:
    lines: list[str] = ["# Session Summaries", ""]
    for session in sorted(sessions.values(), key=lambda item: item.get("sort_time", ""), reverse=True):
        lines.extend(
            [
                f"## {session['session_id']}",
                "",
                f"- Time: {session.get('start_time') or 'unknown'} -> {session.get('end_time') or 'unknown'}",
                f"- Source files: {', '.join(session.get('source_files', []))}",
                f"- Messages/events: {session.get('message_count', 0)}",
                f"- Roles: {json.dumps(session.get('role_counts', {}), ensure_ascii=False)}",
                f"- Events: {json.dumps(session.get('event_counts', {}), ensure_ascii=False)}",
                f"- Commands: {session.get('command_count', 0)}",
                f"- Tests/build/lint: {session.get('test_command_count', 0)} / {session.get('build_command_count', 0)} / {session.get('lint_command_count', 0)}",
                f"- Errors: {session.get('error_count', 0)}",
                f"- User correction signals: {session.get('correction_signal_count', 0)}",
                f"- Parser confidence: {', '.join(session.get('parser_confidence', []))}",
                "",
            ]
        )
        if session.get("first_user_messages"):
            lines.append("### First User Messages")
            for message in session["first_user_messages"]:
                lines.extend(["", "```text", message, "```"])
        if session.get("first_assistant_messages"):
            lines.append("### First Assistant Messages")
            for message in session["first_assistant_messages"]:
                lines.extend(["", "```text", message, "```"])
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def prepare_outputs(out_dir: Path) -> dict[str, Path]:
    paths = {
        "root": out_dir,
        "sanitized": out_dir / "sanitized",
        "parsed": out_dir / "parsed",
        "reports": out_dir / "reports",
    }
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)
    return paths


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepare AI tool logs for ai-usage-review.")
    parser.add_argument("--input", action="append", required=True, help="Log file or directory. Repeat as needed.")
    parser.add_argument("--out", default=f".scratch/ai-usage-review/{now_run_id()}", help="Output directory.")
    parser.add_argument("--tool", default="auto", choices=("auto", "codex", "claude-code", "generic"))
    parser.add_argument("--mode", default="batch", choices=("batch", "single"))
    parser.add_argument("--session-id", help="Select one session by exact or partial session id.")
    parser.add_argument("--recent", type=int, help="Select the most recent N sessions after other filters.")
    parser.add_argument("--date-from", help="Inclusive start date, YYYY-MM-DD or ISO datetime.")
    parser.add_argument("--date-to", help="Inclusive end date, YYYY-MM-DD or ISO datetime.")
    parser.add_argument("--keyword", action="append", help="Keep sessions containing this keyword. Repeat as needed.")
    parser.add_argument("--max-event-chars", type=int, default=20000)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    out_dir = Path(args.out)
    output_paths = prepare_outputs(out_dir)
    files = candidate_files(args.input)
    redactor = Redactor()

    events: list[dict[str, Any]] = []
    skipped: list[str] = []

    for path in files:
        try:
            raw_text = read_text(path)
        except OSError as exc:
            skipped.append(f"{path}: {exc}")
            continue

        sanitized_text = redactor.redact_text(raw_text)
        try:
            mtime = datetime.fromtimestamp(path.stat().st_mtime).isoformat()
        except OSError:
            mtime = ""
        fallback_session = stable_id(str(path.resolve()), "file")

        jsonl_rows = parse_jsonl(sanitized_text)
        if jsonl_rows is not None:
            parsed_events = extract_events_from_json(
                jsonl_rows, path, fallback_session, mtime, args.max_event_chars
            )
        else:
            json_doc = parse_json_document(sanitized_text)
            if json_doc is not None:
                parsed_events = extract_events_from_json(
                    json_doc, path, fallback_session, mtime, args.max_event_chars
                )
            else:
                parsed_events = extract_events_from_text(
                    sanitized_text, path, fallback_session, mtime, args.max_event_chars
                )
        events.extend(parsed_events)

    sessions = build_sessions(events)
    selected_ids = select_sessions(sessions, args)
    selected_ids = apply_keyword_filter(events, selected_ids, args.keyword)
    selected_events = [event for event in events if event.get("session_id") in selected_ids]
    selected_sessions = {session_id: sessions[session_id] for session_id in sorted(selected_ids)}

    write_jsonl(output_paths["sanitized"] / "sanitized_events.jsonl", selected_events)
    write_json(output_paths["parsed"] / "sessions.json", selected_sessions)
    write_session_summaries(output_paths["parsed"] / "session_summaries.md", selected_sessions)
    write_json(
        output_paths["root"] / "redaction_report.json",
        {
            "inputs": args.input,
            "tool": args.tool,
            "mode": args.mode,
            "files_seen": len(files),
            "files_skipped": skipped,
            "events_seen": len(events),
            "events_selected": len(selected_events),
            "sessions_seen": len(sessions),
            "sessions_selected": len(selected_sessions),
            "redaction_counts": dict(redactor.counts),
            "output_dir": str(out_dir),
        },
    )

    print(f"[OK] files: {len(files)}")
    print(f"[OK] sessions selected: {len(selected_sessions)}")
    print(f"[OK] output: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
