# Out-of-Scope 知识库

仓库中的 `.out-of-scope/` 目录保存被拒绝功能请求的持久记录。它有两个目的：

1. **组织记忆** — 记录某功能为什么被拒绝，避免 issue 关闭后理由丢失
2. **去重** — 当新 issue 与过去拒绝过的请求匹配时，skill 可以浮出之前的决策，而不是重新争论

## 目录结构

```
.out-of-scope/
├── dark-mode.md
├── plugin-system.md
└── graphql-api.md
```

每个 **概念** 一个文件，不是每个 issue 一个文件。多个请求同一件事的 issues 归到同一个文件下。

## 文件格式

文件应以放松、可读的风格编写，更像一篇短设计文档，而不是数据库条目。使用段落、代码示例和例子，让第一次看到的人也能理解理由并觉得有用。

```markdown
# Dark Mode

This project does not support dark mode or user-facing theming.

## Why this is out of scope

The rendering pipeline assumes a single color palette defined in
`ThemeConfig`. Supporting multiple themes would require:

- A theme context provider wrapping the entire component tree
- Per-component theme-aware style resolution
- A persistence layer for user theme preferences

This is a significant architectural change that doesn't align with the
project's focus on content authoring. Theming is a concern for downstream
consumers who embed or redistribute the output.

```ts
// The current ThemeConfig interface is not designed for runtime switching:
interface ThemeConfig {
  colors: ColorPalette; // single palette, resolved at build time
  fonts: FontStack;
}
```

## Prior requests

- #42 — "Add dark mode support"
- #87 — "Night theme for accessibility"
- #134 — "Dark theme option"
```

### 命名文件

为概念使用简短、描述性的 kebab-case 名称：`dark-mode.md`、`plugin-system.md`、`graphql-api.md`。名称应足够可识别，让人浏览目录时无需打开文件也知道拒绝了什么。

### 编写理由

理由要实质性；不要写“我们不想要”，而要写为什么。好理由会引用：

- 项目范围或哲学（“本项目聚焦 X；theming 是下游关注点”）
- 技术约束（“支持它需要 Y，而这与我们的 Z 架构冲突”）
- 战略决策（“我们选择 A 而不是 B，因为……”）

理由要持久。避免引用临时情况（“我们现在太忙”）；那不是真拒绝，而是延期。

## 何时检查 `.out-of-scope/`

在 triage 期间（第 1 步：收集上下文），读取 `.out-of-scope/` 中所有文件。评估新 issue 时：

- 检查该请求是否匹配现有 out-of-scope 概念
- 匹配按概念相似度，不按关键词；“night theme” 匹配 `dark-mode.md`
- 如果匹配，向维护者浮出：“This is similar to `.out-of-scope/dark-mode.md` — we rejected this before because [reason]. Do you still feel the same way?”

维护者可以：

- **确认** — 新 issue 添加到现有文件的 “Prior requests” 列表，然后关闭
- **重新考虑** — 删除或更新 out-of-scope 文件，issue 走正常 triage
- **不同意** — issues 相关但不同，继续正常 triage

## 何时写入 `.out-of-scope/`

只有当一个 **enhancement**（不是 bug）被拒绝为 `wontfix` 时才写入。enhancement PR 也一样适用；被拒绝的 PR 会记录在这里，避免同一请求以新代码形式回来。

不要在某东西因为 **已经实现** 而作为 `wontfix` 关闭时写入这里。那是已构建功能，不是被拒绝功能；记录它会用假拒绝污染去重检查。相反，关闭评论应指向该功能已存在的位置。

流程：

1. 维护者决定某个功能请求超出范围
2. 检查是否已有匹配的 `.out-of-scope/` 文件
3. 如果有：把新 issue 追加到 “Prior requests” 列表
4. 如果没有：用概念名、decision、reason 和第一个 prior request 创建新文件
5. 在 issue 上发布评论，解释决策并提到 `.out-of-scope/` 文件
6. 使用 `wontfix` label 关闭 issue

## 更新或移除 out-of-scope 文件

如果维护者改变了对某个过去拒绝概念的看法：

- 删除 `.out-of-scope/` 文件
- skill 不需要重新打开旧 issues；它们是历史记录
- 触发重新考虑的新 issue 继续正常 triage
