# Issue tracker: GitLab

本仓库的 issues 和 PRD 作为 GitLab issues 存放。所有操作使用 [`glab`](https://gitlab.com/gitlab-org/cli) CLI。

## 约定

- **创建 issue**：`glab issue create --title "..." --description "..."`。多行 description 使用 heredoc。传 `--description -` 可打开编辑器。
- **读取 issue**：`glab issue view <number> --comments`。用 `-F json` 获取机器可读输出。
- **列出 issues**：`glab issue list -F json`，配合适当的 `--label` 过滤。
- **评论 issue**：`glab issue note <number> --message "..."`。GitLab 把 comments 称为 “notes”。
- **应用 / 移除 labels**：`glab issue update <number> --label "..."` / `--unlabel "..."`。多个 labels 可用逗号分隔，或重复传 flag。
- **关闭**：`glab issue close <number>`。`glab issue close` 不接受关闭评论，所以先用 `glab issue note <number> --message "..."` 发布解释，再关闭。
- **Merge requests**：GitLab 把 PR 称为 “merge requests”。使用 `glab mr create`、`glab mr view`、`glab mr note` 等；形状与 `gh pr ...` 相同，只是用 `mr` 替代 `pr`，用 `note`/`--message` 替代 `comment`/`--body`。

从 `git remote -v` 推断仓库；在 clone 内运行时，`glab` 会自动做到。

## Merge requests 作为 triage 入口

**MRs as a request surface: no.** _（如果本仓库把外部 merge requests 当作功能请求，将其设为 `yes`；`/triage` 会读取此标志。）_

设为 `yes` 时，MR 会使用 `glab mr` 等价命令经过与 issue 相同的 labels 和 states：

- **读取 MR**：`glab mr view <number> --comments`，以及用 `glab mr diff <number>` 获取 diff。
- **列出用于 triage 的外部 MR**：`glab mr list -F json`，然后只保留作者不是项目 member/owner 的 MR（贡献者的 MR，不是维护者正在做的工作）。
- **评论 / 打标签 / 关闭**：`glab mr note`、`glab mr update --label`/`--unlabel`、`glab mr close`。

不同于 GitHub，GitLab 的 issues 和 MRs 分开编号，所以只要知道维护者指的是哪个表面，`#42` 就没有歧义。

## 当 skill 说 “publish to the issue tracker”

创建一个 GitLab issue。

## 当 skill 说 “fetch the relevant ticket”

运行 `glab issue view <number> --comments`。
