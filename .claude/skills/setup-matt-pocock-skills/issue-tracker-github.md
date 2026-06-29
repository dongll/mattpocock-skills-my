# Issue tracker: GitHub

本仓库的 issues 和 PRD 作为 GitHub issues 存放。所有操作使用 `gh` CLI。

## 约定

- **创建 issue**：`gh issue create --title "..." --body "..."`。多行 body 使用 heredoc。
- **读取 issue**：`gh issue view <number> --comments`，用 `jq` 过滤 comments，并同时获取 labels。
- **列出 issues**：`gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`，配合适当的 `--label` 和 `--state` 过滤。
- **评论 issue**：`gh issue comment <number> --body "..."`
- **应用 / 移除 labels**：`gh issue edit <number> --add-label "..."` / `--remove-label "..."`
- **关闭**：`gh issue close <number> --comment "..."`

从 `git remote -v` 推断仓库；在 clone 内运行时，`gh` 会自动做到。

## Pull requests 作为 triage 入口

**PRs as a request surface: no.** _（如果本仓库把外部 PR 当作功能请求，将其设为 `yes`；`/triage` 会读取此标志。）_

设为 `yes` 时，PR 会使用 `gh pr` 等价命令经过与 issue 相同的 labels 和 states：

- **读取 PR**：`gh pr view <number> --comments`，以及用 `gh pr diff <number>` 获取 diff。
- **列出用于 triage 的外部 PR**：`gh pr list --state open --json number,title,body,labels,author,authorAssociation,comments`，然后只保留 `authorAssociation` 为 `CONTRIBUTOR`、`FIRST_TIME_CONTRIBUTOR` 或 `NONE` 的 PR（排除 `OWNER`/`MEMBER`/`COLLABORATOR`）。
- **评论 / 打标签 / 关闭**：`gh pr comment`、`gh pr edit --add-label`/`--remove-label`、`gh pr close`。

GitHub 在 issues 和 PRs 之间共享同一编号空间，所以裸 `#42` 可能是二者之一；先用 `gh pr view 42` 解析，失败再回退到 `gh issue view 42`。

## 当 skill 说 “publish to the issue tracker”

创建一个 GitHub issue。

## 当 skill 说 “fetch the relevant ticket”

运行 `gh issue view <number> --comments`。
