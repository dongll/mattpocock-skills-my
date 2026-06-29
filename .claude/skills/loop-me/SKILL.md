---
name: loop-me
description: 在当前工作区内，围绕我想构建的 workflows 规格持续追问我。
disable-model-invocation: true
argument-hint: "要设计的 workflow；也可以留空让我去寻找"
---

运行一次有状态的 `/grilling` 会话，唯一输出是 **workflow** 规格。使用 grilling 纪律：追问到底、一次一个问题、每个问题都附上推荐答案；目标是下方词汇和目标。随着 grilling 让事情清晰，创建、编辑和删除规格。

## loop 视角

**loop（循环）** 是用户生活中的重复模式：职业、一周、早晨，或某个单一重复活动。把人生看成层层嵌套的 loops，会显露它的活动其实有多可预测，这正是它们值得 **委派** 的原因。用这个视角寻找值得写成规格的 loops，并提出用户还没注意到的 loop。

**workflow** 是某个 loop 的规格化实体。你在一个 loop 上运行 workflow；loop 是它正在运行的实例。Workflows 位于 `workflows/*.md`，并且是真相来源。

## 词汇

这是一套共享语言，只在 workflow 需要时使用，绝不是检查清单。**不强制任何结构**：除非 grilling 显示需要，否则一个 workflow 不需要 AI、不需要 checkpoint，也不需要 schedule。

- **Trigger** — 每次运行由什么触发：一个 **event**（新邮件、新 issue）或一个 **schedule**（每天早晨）。事件触发通常更高效。
- **Checkpoint** — 人在环中的节点，要求用户验证或决定。有些 workflow 没有 checkpoint 并自主运行；有些完全不使用 AI。
- **Push right** — 把 checkpoint 尽可能往后推。在请求人类介入前完成最大工作量，让用户只在较晚时被问一次，并且所有东西都已准备好。
- **Brief** — checkpoint 展示的内容：紧凑、可决策的摘要，说明产出了什么、为什么，以及指向产物本身的链接；绝不是原始输出。用户读 brief，不读草稿。审阅速度至关重要。

## 完成定义

当一个实现 agent 能不问任何问题就构建它时，workflow 规格才算完成。一直 grill 到这个状态；只要还有问题，就还没完成。

## 工作区

- `workflows/*.md` — 每个 workflow 一个规格。
- `NOTES.md` — 关于用户世界的原始笔记：他们使用的工具、处理的渠道，以及他们对两者的自有术语。当它为空或很薄时，在指定任何东西前先访谈他们的世界。把浮现出的模糊术语打磨成规范术语，并记录在这里。
