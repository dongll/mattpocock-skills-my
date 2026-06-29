---
name: improve-codebase-architecture
description: 扫描代码库中的深化机会，把结果呈现为可视化 HTML 报告，然后围绕用户选择的候选继续追问。
disable-model-invocation: true
---

# Improve Codebase Architecture

暴露架构摩擦，并提出 **deepening opportunities（深化机会）**：把浅模块重构成深模块。目标是可测试性和 AI 可导航性。

这个命令受项目领域模型启发，并建立在共享设计词汇上：

- 运行 `/codebase-design` skill 获取架构词汇（**module**、**interface**、**depth**、**seam**、**adapter**、**leverage**、**locality**）及其原则（删除检验、“接口就是测试表面”、“一个 adapter = 假想 seam，两个 = 真实 seam”）。在每条建议中精确使用这些词，不要漂移到 “component”、“service”、“API” 或 “boundary”。
- `CONTEXT.md` 中的领域语言为好 seam 提供命名；`docs/adr/` 中的 ADR 记录这个命令不应重新争论的决策。

## 流程

### 1. 探索

先读取项目领域术语表（`CONTEXT.md`）以及你即将触碰区域的 ADR。

然后使用 Agent 工具并设置 `subagent_type=Explore` 来遍历代码库。不要遵循僵硬启发式；自然探索，并记录你感到摩擦的地方：

- 理解一个概念是否需要在许多小模块之间来回跳？
- 哪些模块是 **shallow** 的，也就是接口几乎和实现一样复杂？
- 哪些纯函数只是为了可测试性被抽出来，但真正 bug 藏在它们如何被调用里（没有 **locality**）？
- 哪些紧耦合模块会跨 seam 泄漏？
- 代码库哪些部分未测试，或很难通过当前接口测试？

对任何你怀疑浅的东西应用 **删除检验**：删除它会集中复杂度，还是只会移动复杂度？“是，会集中”就是你想要的信号。

### 2. 用 HTML 报告呈现候选

把一个自包含 HTML 文件写到操作系统临时目录，避免任何东西落进仓库。临时目录从 `$TMPDIR` 解析，回退到 `/tmp`（Windows 上用 `%TEMP%`），写到 `<tmpdir>/architecture-review-<timestamp>.html`，保证每次运行都有新文件。为用户打开它：Linux 用 `xdg-open <path>`，macOS 用 `open <path>`，Windows 用 `start <path>`，并告知绝对路径。

报告使用 **Tailwind CDN** 做布局和样式，使用 **Mermaid CDN** 处理图/流程/序列等关系清晰的图。Mermaid 和手写 CSS/SVG 可视化混合使用：关系像图时用 Mermaid（调用图、依赖、序列），想要更编辑化的视觉时用手写 div/SVG（质量图、剖面图、折叠动画）。每个候选都要有 **before/after 可视化**。要视觉化。

每个候选渲染成一张卡片，包含：

- **Files** — 涉及哪些文件/模块
- **Problem** — 当前架构为什么造成摩擦
- **Solution** — 用普通语言说明会改变什么
- **Benefits** — 用 locality 和 leverage 解释，并说明测试如何改善
- **Before / After diagram** — 并排、自定义绘制，展示浅的问题和深化后的形状
- **Recommendation strength** — `Strong`、`Worth exploring`、`Speculative` 三者之一，渲染成 badge

报告末尾加入 **Top recommendation** 小节：你会首先处理哪个候选，以及原因。

**领域内容使用 `CONTEXT.md` 的词汇，架构内容使用 `/codebase-design` 的词汇。** 如果 `CONTEXT.md` 定义了 “Order”，就说 “Order intake module”，不要说 “FooBarHandler”，也不要说 “Order service”。

**ADR 冲突**：如果某个候选与现有 ADR 冲突，只有当摩擦真实到值得重新打开 ADR 时才提出。要在卡片中清楚标记（例如 warning callout：_"contradicts ADR-0007 — but worth reopening because…"_）。不要列出每个理论上被 ADR 禁止的重构。

完整 HTML 脚手架、图形模式和样式指导见 [HTML-REPORT.md](HTML-REPORT.md)。

此时不要提出接口。文件写完后，问用户：“你想探索其中哪一个？”

### 3. Grilling 循环

用户选择一个候选后，运行 `/grilling` skill，和他们一起遍历设计树：约束、依赖、深化后模块的形状、seam 后面放什么、哪些测试保留。

决策清晰时，副作用要就地发生：运行 `/domain-modeling` skill，让领域模型同步更新：

- **给深化后的模块命名时用了 `CONTEXT.md` 中没有的概念？** 把该术语加入 `CONTEXT.md`。如果文件不存在，懒创建。
- **在对话中打磨了一个模糊术语？** 当场更新 `CONTEXT.md`。
- **用户用一个承重原因拒绝了候选？** 提议记录 ADR，措辞为：_"要不要我把这个记录成 ADR，避免未来架构 review 再次建议它？"_ 只有当这个原因确实会帮助未来探索者避免重复建议时才提出；临时理由（“现在不值得”）和显而易见理由要跳过。
- **想为深化后模块探索备选接口？** 运行 `/codebase-design` skill，并使用其中 design-it-twice 的并行 sub-agent 模式。
