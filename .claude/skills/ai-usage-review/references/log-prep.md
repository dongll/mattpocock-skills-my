# 日志准备

## 来源选择

按以下优先级接受日志来源：

1. 明确的日志文件路径。
2. 明确的日志目录。
3. `session_id`。
4. 指定目录中的最近 `N` 次会话。
5. 指定目录中的日期范围。
6. 指定目录中的可选关键词筛选。

不默认扫描整台机器、用户主目录或无关项目目录。用户只说“最近会话”但没有给来源目录时，先要求提供日志目录或工具导出位置。

## 首版支持来源

优先支持 Codex 和 Claude Code 日志，同时支持通用 JSON、JSONL、Markdown、纯文本和导出的会话摘要。

Cursor、Windsurf、ZCode 等工具在格式未知时按通用日志处理。解析置信度低时，也要生成脱敏后的文件级片段，并标记解析置信度较低。

## 单次会话指定

单次会话可以通过以下方式指定：

- 一个明确文件
- `session_id`
- `recent 1`
- 解析后只命中一个会话的日期范围
- 没有本地日志时，基于当前可见对话复盘

如果用户要求复盘当前对话，需要说明本次复盘是拥有完整工具/文件证据，还是只有可见对话证据。

## 脱敏要求

日志内容进入分析前必须脱敏。识别并替换：

- API Key、Access Token、Refresh Token、Cookie、Session、JWT、Secret、密码
- 数据库连接串、私钥、证书和凭据
- 内网 IP、服务器地址、内部 URL
- 客户名称、真实用户数据、订单数据、手机号、邮箱、身份证号
- 完整本地路径

报告中可以展示敏感信息类型、数量和大致来源位置，但不能展示完整密钥值或隐私原文。

## 准备脚本

处理原始日志时使用内置脚本：

```bash
python <skill-dir>/scripts/prepare_ai_logs.py --input <file-or-dir> --out .scratch/ai-usage-review/<run-id>
```

常用选项：

```bash
--tool auto|codex|claude-code|generic
--mode batch|single
--session-id <id>
--recent <n>
--date-from YYYY-MM-DD
--date-to YYYY-MM-DD
--keyword <text>
```

预期输出：

- `sanitized/sanitized_events.jsonl`
- `parsed/sessions.json`
- `parsed/session_summaries.md`
- `redaction_report.json`
- `reports/` 目录，用于保存最终复盘报告

分析时优先使用 `session_summaries.md` 和 `sessions.json`。
