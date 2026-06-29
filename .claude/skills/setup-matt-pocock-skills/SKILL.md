---
name: setup-matt-pocock-skills
description: 为本仓库配置工程 skills：设置 issue tracker、triage 标签词汇和领域文档布局。第一次使用其他工程 skills 前运行一次。
disable-model-invocation: true
---

# Setup Matt Pocock's Skills

为工程 skills 假定存在的每仓库配置搭脚手架：

- **Issue tracker** — issue 存放在哪里（默认 GitHub；本地 markdown 也开箱支持）
- **Triage labels** — 五个标准分诊角色使用的字符串
- **Domain docs** — `CONTEXT.md` 和 ADR 的位置，以及消费者读取规则

这是一个由提示驱动的 skill，不是确定性脚本。先探索，展示发现，向用户确认，然后再写入。

## 流程

### 1. 探索

查看当前仓库，理解起始状态。读取已经存在的内容；不要假设：

- `git remote -v` 和 `.git/config` — 这是 GitHub 仓库吗？是哪一个？
- 仓库根目录的 `AGENTS.md` 和 `CLAUDE.md` — 是否存在？其中是否已有 `## Agent skills` 小节？
- 根目录的 `CONTEXT.md` 和 `CONTEXT-MAP.md`
- `docs/adr/` 以及任何 `src/*/docs/adr/` 目录
- `docs/agents/` — 这个 skill 之前是否已经产出过内容？
- `.scratch/` — 表明仓库可能已经在使用本地 markdown issue tracker 约定

### 2. 展示发现并询问

总结已有内容和缺失内容。然后带用户逐个做三个决定：**一次只展示一个小节**，拿到用户答案后再进入下一个。不要一次性抛出三项。

假设用户不知道这些术语含义。每个小节先用短说明开头（它是什么，为什么这些 skills 需要它，如果选择不同会改变什么），然后展示选项和默认值。

**小节 A — Issue tracker。**

> 说明：“issue tracker” 是这个仓库中 issue 存放的位置。`to-issues`、`triage`、`to-prd` 和 `qa` 等 skills 会读写它；它们需要知道是调用 `gh issue create`、在 `.scratch/` 下写 markdown 文件，还是遵循你描述的其他流程。请选择你实际用来跟踪这个仓库工作的地方。

默认姿态：这些 skills 是为 GitHub 设计的。如果 `git remote` 指向 GitHub，就建议 GitHub。如果 `git remote` 指向 GitLab（`gitlab.com` 或自托管主机），就建议 GitLab。否则（或用户偏好时）提供：

- **GitHub** — issues 位于仓库的 GitHub Issues（使用 `gh` CLI）
- **GitLab** — issues 位于仓库的 GitLab Issues（使用 [`glab`](https://gitlab.com/gitlab-org/cli) CLI）
- **Local markdown** — issues 作为文件位于本仓库 `.scratch/<feature>/` 下（适合个人项目或没有 remote 的仓库）
- **Other**（Jira、Linear 等）— 请用户用一段话描述 workflow；skill 会把它记录为自由文本

当且仅当用户选择 **GitHub** 或 **GitLab** 时，问一个追问：

> 说明：开源仓库常把功能请求作为 pull request 接收，而不只是 issue；PR 是附带代码的 issue。如果开启这个选项，`/triage` 会把 _外部_ PR 拉入同一个队列，并让它们经过和 issue 相同的标签和状态（协作者正在进行的 PR 不会被处理）。如果 PR 不是你的需求入口，就保持关闭。

- **PRs as a request surface** — yes / no（默认：no）。把答案记录到 `docs/agents/issue-tracker.md`。对于 local-markdown 和其他 tracker，跳过这个问题，因为它们没有 PR。

**小节 B — Triage label vocabulary。**

> 说明：当 `triage` skill 处理传入 issue 时，它会让 issue 经过一个状态机：需要评估、等待报告者、准备好给 AFK agent 接手、准备好给人类处理，或不会修复。为此它需要应用与你 issue tracker 中实际配置相匹配的标签（或等价物）。如果仓库已经使用不同标签名（例如 `bug:triage` 而不是 `needs-triage`），在这里映射它们，避免 skill 创建重复标签。

五个标准角色：

- `needs-triage` — 维护者需要评估
- `needs-info` — 等待报告者提供更多信息
- `ready-for-agent` — 已完整指定，适合 AFK agent（无需人类上下文即可接手）
- `ready-for-human` — 需要人类实现
- `wontfix` — 不会处理

默认值：每个角色字符串等于角色名。询问用户是否要覆盖任何一个。如果 issue tracker 没有现有标签，默认值即可。

**小节 C — Domain docs。**

> 说明：一些 skills（`improve-codebase-architecture`、`diagnosing-bugs`、`tdd`）会读取 `CONTEXT.md` 来学习项目领域语言，并读取 `docs/adr/` 了解过去的架构决策。它们需要知道仓库是一个全局上下文，还是多个上下文（例如前后端各自有上下文的 monorepo），这样才能看对位置。

确认布局：

- **Single-context** — 根目录一个 `CONTEXT.md` + `docs/adr/`。多数仓库如此。
- **Multi-context** — 根目录 `CONTEXT-MAP.md` 指向各上下文自己的 `CONTEXT.md` 文件（通常是 monorepo）。

### 3. 确认并编辑

向用户展示草稿：

- 将要加入所编辑 `CLAUDE.md` / `AGENTS.md` 的 `## Agent skills` 块（选择规则见第 4 步）
- `docs/agents/issue-tracker.md`、`docs/agents/triage-labels.md`、`docs/agents/domain.md` 的内容

允许用户在写入前修改。

### 4. 写入

**选择要编辑的文件：**

- 如果 `CLAUDE.md` 存在，编辑它。
- 否则如果 `AGENTS.md` 存在，编辑它。
- 如果两者都不存在，问用户要创建哪一个；不要替他们选择。

当 `CLAUDE.md` 已存在时，绝不要创建 `AGENTS.md`（反之亦然）；始终编辑已经存在的那个。

如果所选文件中已经存在 `## Agent skills` 块，就原地更新其内容，不要追加重复块。不要覆盖周围章节中的用户编辑。

该块：

```markdown
## Agent skills

### Issue tracker

[一句话总结 issue 跟踪在哪里，以及外部 PR 是否是 triage 入口]. See `docs/agents/issue-tracker.md`.

### Triage labels

[一句话总结标签词汇]. See `docs/agents/triage-labels.md`.

### Domain docs

[一句话总结布局，即 "single-context" 或 "multi-context"]. See `docs/agents/domain.md`.
```

然后使用此 skill 文件夹中的 seed templates 作为起点，写入三个 docs 文件：

- [issue-tracker-github.md](./issue-tracker-github.md) — GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md) — GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md) — 本地 markdown issue tracker
- [triage-labels.md](./triage-labels.md) — 标签映射
- [domain.md](./domain.md) — 领域文档消费者规则 + 布局

对于 “other” issue tracker，根据用户描述从零编写 `docs/agents/issue-tracker.md`。

### 5. 完成

告诉用户 setup 已完成，以及哪些工程 skills 现在会读取这些文件。说明他们以后可以直接编辑 `docs/agents/*.md`；只有在想切换 issue tracker 或从头重来时才需要重新运行这个 skill。
