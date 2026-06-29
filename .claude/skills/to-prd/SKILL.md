---
name: to-prd
description: 把当前对话整理成 PRD 并发布到项目 issue tracker；不访谈，只综合已经讨论过的内容。
disable-model-invocation: true
---

这个 skill 使用当前对话上下文和代码库理解来产出 PRD。不要访谈用户，只综合你已经知道的内容。

issue tracker 和 triage 标签词汇应已经提供给你；如果没有，运行 `/setup-matt-pocock-skills`。

## 流程

1. 如果还没有探索仓库，就探索以理解代码库当前状态。整个 PRD 都使用项目领域术语表词汇，并尊重你触碰区域的 ADR。

2. 勾勒你将在哪些 seam 上测试该 feature。优先使用现有 seam，而不是创建新 seam。使用尽可能高的 seam。如果需要新 seam，也在尽可能高的位置提出。代码库中的 seam 越少越好，理想数量是一个。

和用户确认这些 seam 是否符合他们预期。

3. 使用下方模板编写 PRD，然后发布到项目 issue tracker。应用 `ready-for-agent` triage label；无需额外 triage。

<prd-template>

## Problem Statement

从用户视角描述用户正在面对的问题。

## Solution

从用户视角描述问题的解决方案。

## User Stories

一份很长的编号用户故事列表。每条用户故事格式如下：

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

这份用户故事列表应极其全面，覆盖该 feature 的所有方面。

## Implementation Decisions

已做实现决策列表。可包括：

- 将构建/修改的模块
- 将修改的模块接口
- 来自开发者的技术澄清
- 架构决策
- Schema 变化
- API contracts
- 具体交互

不要包含具体文件路径或代码片段。它们可能很快过期。

例外：如果某个 prototype 产出的片段比 prose 更精确地编码了决策（状态机、reducer、schema、type shape），可以内联在相关 decision 中，并简短说明它来自 prototype。裁剪到决策密集部分；不是可运行 demo，只保留重要片段。

## Testing Decisions

已做测试决策列表。包含：

- 什么是好测试的描述（只测试外部行为，不测试实现细节）
- 将被测试的模块
- 测试的先例（即代码库中类似测试类型）

## Out of Scope

描述本 PRD 范围外的东西。

## Further Notes

关于该 feature 的任何进一步说明。

</prd-template>
