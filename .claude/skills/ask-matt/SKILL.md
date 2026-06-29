---
name: ask-matt
description: 询问当前情况适合哪个 skill 或流程。它是本仓库中用户调用型 skills 的路由器。
disable-model-invocation: true
---

# Ask Matt

你不可能记住每个 skill，所以先问。

**flow（流程）** 是一条穿过多个 skills 的路径。多数路径都沿着一条 **main flow（主流程）** 前进，另有两条 **on-ramp（入口匝道）** 会并入主流程。其余 skill 都是独立使用的。

## 主流程：想法 → 交付

这是大多数工作的路线：你有一个想法，并想把它构建出来。

1. **`/requirements-analysis`** — 在设计或实现前澄清模糊功能想法：问题、用户、范围、验收标准和开放问题。代码库中的产品需求从这里开始。如果这是没有明确产品需求形态的更宽泛设计，用 **`/grill-with-docs`**。（没有代码库？用 `/grill-me`，见“独立使用”。）
2. **分支：能否在对话中解决所有问题？** 如果某个问题需要一个可运行的答案（状态、业务逻辑、必须看见的 UI），就通过原型绕行，并用 **`/handoff`** 在两个方向上衔接（见“跨会话”）：
   - 先用 **`/handoff`** 导出，然后基于该文件打开一个新会话；
   - 用 **`/prototype`** 通过一次性代码回答问题；
   - 再用 **`/handoff`** 带回学到的东西，并在原始想法线程中引用它。
3. **分支：这是多会话构建吗？**
   - **是** → **`/to-prd`**（把线程转成 PRD）→ **`/to-issues`**（把 PRD 拆成可独立领取的 issue）。因为这些 issue 相互独立，**每个 issue 之间都要清空上下文**：为每个 issue 开一个新会话，并把 PRD 和单个 issue 传给 **`/implement`**。
   - **否** → 就在同一个上下文窗口中直接使用 **`/implement`**。

### 上下文卫生

步骤 1 到 3 要保持在 **一个不断开的上下文窗口** 中，不要压缩或清空，直到 `/to-issues` 之后。这样 grilling、PRD 和 issues 都能建立在同一套思考之上。之后每个 `/implement` 再从对应 issue 新开上下文。

这个做法的上限是 **[smart zone](https://www.aihero.dev/ai-coding-dictionary/smart-zone)**：也就是模型仍能敏锐推理的上下文窗口范围（前沿模型大约 120k tokens）。如果会话在 `/to-issues` 前接近这个范围，不要在退化状态下硬撑；用 `/handoff`，然后在新线程继续。

## 入口匝道

一种会生成工作的起始情境，随后并入主流程。

- **Bug 和需求堆积起来** → **`/triage`**。它会让 issue 经过分诊角色，并产出 agent-ready 的 issue，后续由 **`/implement`** 接手。

  Triage 只用于 **不是你创建的** issue：bug 报告、传入的功能请求，以及其他原始到达的事项。`/to-issues` 产出的 issue 已经是 agent-ready，**不要再 triage 它们**。

## 代码库健康

这不是功能工作，而是维护工作。

- **`/improve-codebase-architecture`** — 有空时运行，用来保持代码库适合 agent 操作。它会暴露深化机会；选择其中一个机会就会 _生成一个想法_，可带入主流程的 `/grill-with-docs`。

## 跨会话

- **`/handoff`** — 当一个线程快满了，或你需要分支出去（例如进入 `/prototype` 会话）时，它会把对话压缩成一个 markdown 文件。你不要在原地继续，而是 **打开新会话并引用那个文件** 来迁移上下文。它是在两个上下文窗口之间架桥，两个方向都可用。当你想要 **新会话**，但又需要 **保留当前对话** 时使用。
- **`/compact`**（内置）— 留在 **同一个对话** 中，让早期轮次被摘要。它适合在 **阶段之间的明确断点** 使用，并且你不介意丢失逐字历史。不要在阶段中途 compact；agent 可能会迷路。`/handoff` 是分叉；`/compact` 是继续。

## 独立使用

完全不在主流程上。

- **`/grill-me`** — 和 `/grill-with-docs` 一样追问到底，但用于 **没有代码库** 的情况。它是无状态的：不会在本地保存东西，也不会构建 `CONTEXT.md`。用它来打磨任何不落在仓库里的计划或设计。
- **`/teach`** — 使用当前目录作为有状态工作区，跨多个会话学习一个概念。
- **`/writing-great-skills`** — 编写和编辑好 skill 的参考资料。

## 前置条件

**`/setup-matt-pocock-skills`** — 第一次使用工程流程前运行，用来配置 issue tracker、triage 标签，以及其他 skills 假定存在的文档布局。自定义 issue tracker 也支持。
