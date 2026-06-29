---
name: to-issues
description: 使用 tracer-bullet 垂直切片，把计划、规格或 PRD 拆成 issue tracker 上可独立领取的 issues。
disable-model-invocation: true
---

# To Issues

使用垂直切片（tracer bullets）把计划拆成可独立领取的 issues。

issue tracker 和 triage 标签词汇应已经提供给你；如果没有，运行 `/setup-matt-pocock-skills`。

## 流程

### 1. 收集上下文

基于对话上下文中已有的内容工作。如果用户用参数传入 issue 引用（issue 编号、URL 或路径），从 issue tracker 获取它，并读取完整 body 和 comments。

### 2. 探索代码库（可选）

如果尚未探索代码库，就探索以理解当前代码状态。Issue 标题和描述应使用项目领域术语表中的词汇，并尊重你触碰区域的 ADR。

寻找通过 prefactor 让实现更容易的机会。“先让改变变容易，再做容易的改变。”

### 3. 起草垂直切片

把计划拆成 **tracer bullet** issues。每个 issue 都是一条细的垂直切片，端到端切穿所有集成层，而不是某一层的水平切片。

<vertical-slice-rules>

- 每个 slice 都交付一条穿过每层（schema、API、UI、tests）的窄但完整路径
- 完成的 slice 可以独立 demo 或验证
- 任何 prefactoring 都应先做

</vertical-slice-rules>

### 4. 询问用户

把拟议拆分作为编号列表展示。每个 slice 显示：

- **Title**：简短描述名
- **Blocked by**：哪些其他 slices（如有）必须先完成
- **User stories covered**：它覆盖哪些用户故事（如果源材料包含）

询问用户：

- 粒度感觉对吗？（太粗 / 太细）
- 依赖关系是否正确？
- 是否有 slice 应合并或进一步拆分？

迭代直到用户批准拆分。

### 5. 发布 issues 到 issue tracker

对每个批准的 slice，在 issue tracker 上发布一个新 issue。使用下方 issue body 模板。这些 issues 被视为 ready for AFK agents，所以除非另有指示，发布时应用正确 triage label。

按依赖顺序发布 issues（阻塞项先发布），这样可以在 “Blocked by” 字段中引用真实 issue 标识符。

<issue-template>
## Parent

对 issue tracker 上父 issue 的引用（如果来源是既有 issue；否则省略此小节）。

## What to build

对这个垂直切片的简洁描述。描述端到端行为，不要按层逐条描述实现。

避免具体文件路径或代码片段；它们很快会过期。例外：如果某个 prototype 产出的片段比 prose 更精确地编码了决策（状态机、reducer、schema、type shape），可以内联在这里，并简短说明它来自 prototype。裁剪到决策密集部分；不是可运行 demo，只保留重要片段。

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

## Blocked by

- 对阻塞 ticket 的引用（如有）

如果没有阻塞，则写 “None - can start immediately”。

</issue-template>

不要关闭或修改任何父 issue。
