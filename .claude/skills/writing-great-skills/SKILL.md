---
name: writing-great-skills
description: 编写和编辑好 skills 的参考资料：让 skill 可预测的词汇和原则。
disable-model-invocation: true
---

skill 的存在，是为了从随机系统中榨出确定性。**Predictability（可预测性）** 是根本美德：agent 每次采取相同的 _过程_，而不是产出相同结果。下面每个杠杆都服务于它。

**加粗术语** 都在 [`GLOSSARY.md`](GLOSSARY.md) 中定义；完整含义去那里查。

## Invocation

两种选择，各自交换不同成本：

- **model-invoked** skill 保留 **description**，所以 agent 可以自主触发它，其他 skills 也能触达它（你仍然可以手动输入它的名字）。它会贡献 **context load**：description 每轮都位于上下文窗口中。机制：省略 `disable-model-invocation`，并写一个面向模型、带丰富触发措辞的 description（“Use when the user wants…, mentions…”）。
- **user-invoked** skill 会把 description 从 agent 可见范围中剥离：只有你输入它的名字才能调用它，其他 skill 不能调用它。没有 context load，但会花费 **cognitive load**：_你_ 是必须记住它存在的索引。机制：设置 `disable-model-invocation: true`；`description` 变成人类可见的一行摘要，去掉触发列表。

只有当 agent 必须自己触发该 skill，或另一个 skill 必须能触达它时，才选择 model-invocation。如果它只会手动触发，就让它 user-invoked，不付 context load。

当 user-invoked skills 多到你记不住时，堆积的 cognitive load 用 **router skill** 治疗：一个 user-invoked skill，列出其他 skills 以及何时使用它们。

## 编写 description

model-invoked **description** 做两件事：说明 skill 是什么，并列出应触发它的 **branches**。每个词都会增加 **context load**，所以 description 比正文更需要严苛修剪：

- **把 skill 的 leading word 前置** — description 是它做 invocation 工作的地方。
- **每个 branch 一个触发器。** 只是重命名单个 branch 的同义说法是 **duplication**；“build features using TDD … asks for test-first development” 是同一个 branch 写了两遍。合并它们，只保留真正不同的 branches。
- **删掉正文里已有的身份说明。** description 只保留触发条件，以及任何 “when another skill needs…” 的可达性条款。

## 信息层级

skill 由两类内容组成：**steps** 和 **reference**。它们可自由混合：一个 skill 可以全是 steps、全是 reference，或两者都有。核心决策是使用哪一类，以及每一类位于 **information hierarchy** 的哪一层。这是一架梯子，按 agent 多么立即需要该材料排序：

1. **In-skill step** — `SKILL.md` 中的有序行动，主层级：agent 做什么，以及顺序。每一步都以 **completion criterion** 结束，也就是告诉 agent 工作已完成的条件。让它 _可检查_（agent 能区分完成/未完成吗？），并在重要时 _穷尽_（“每个修改过的模型都被 accounted for”，而不是“产出变更列表”）；模糊标准会诱发 **premature completion**。
2. **In-skill reference** — `SKILL.md` 中的定义、规则或事实，按需查阅。它经常是合法的扁平同级集合（review 的每条规则在同一层），这是一种好安排，不是坏味道。_这个 skill 全是 reference。_
3. **External reference** — 从 `SKILL.md` 推到独立文件中的 reference，通过 **context pointer** 到达，只在 pointer 触发时加载。（范围从 _disclosed_ reference，也就是像 `GLOSSARY.md` 这样的兄弟文件，仍属于 skill；到完全 **external reference**，位于 skill 系统外，任何 skill 都能指向。）

高要求的 completion criterion 会驱动彻底的 **legwork**，也就是 agent 在工作中做的挖掘；不管 skill 是否有 steps 都如此，因为“每条规则都应用”对扁平 reference 的约束，就像“每一步都完成”对序列的约束。

向下推得太少，顶部会膨胀；向下推得太多，又会隐藏 agent 实际需要的材料。这种张力就是整个决策。

**Progressive disclosure** 是沿梯子向下移动：把内容从 `SKILL.md` 移到链接文件中，让顶部保持清晰。机制：skill 文件夹中的链接 `.md` 文件，并以内容命名（本 skill 把完整定义 disclosed 到 `GLOSSARY.md`）。有些 skills 有多种使用方式，每种不同方式都是一个 **branch**，即不同运行走过 skill 的不同路径。Branching 是最干净的 disclosure 测试：每个 branch 都需要的内容内联，只被某些 branch 触达的内容放到 pointer 后面。**context pointer** 的 _措辞_，而不是目标，决定 agent 何时以及多可靠地触达材料。

梯子决定一段材料 _向下放多远_，**co-location** 则决定它到达该层后 _和什么放在一起_：把一个概念的定义、规则和注意事项放在同一标题下，而不是散落各处。这样读到一部分时，邻近内容也会一起进入上下文。

## 何时拆分

**Granularity** 是你把 skills 切得多细。每一刀都会花费两种 load 之一，所以只有值得时才切。两种切法：

- **按 invocation 切** — 当你有一个应独立触发的不同 **leading word**，或另一个 skill 必须触达它时，拆出一个 **model-invoked** skill。你要为新的常驻 **description** 支付 **context load**，所以独立可达性必须值得。
- **按 sequence 切** — 当一串 **steps** 中后面的步骤（某一步的 **post-completion steps**）会诱使 agent 匆忙越过当前步骤（**premature completion**）时，拆分这段步骤。把后续内容移出视野，会鼓励 agent 对当前任务做更多 **legwork**。

## 修剪

让每个含义保留在一个 **single source of truth**：一个权威位置。这样改变行为只需要编辑一个地方。

检查每一行的 **relevance**：它是否仍然支撑这个 skill 要做的事？

然后逐句寻找 **no-ops**，不只是逐行检查：单独对每个句子运行 no-op 测试；一个句子失败时，删除整句，而不是修剪几个词。要激进；大多数失败 prose 应该被删除，不是改写。

## Leading words

**leading word** 是一个已经存在于模型预训练中的紧凑概念，agent 在运行 skill 时会用它思考（例如 _lesson_、_fog of war_、_tracer bullets_）。它在文本中重复出现（不一定必须频繁；强 leading word 可能只需一次），积累分布式定义，并以最少 tokens 锚定整片行为区域，因为它招募了模型已经拥有的先验。

它服务 predictability 两次。在正文中，它锚定 _execution_：每次该词出现，agent 都会抓取相同行为。在 description 中，它锚定 _invocation_：当同一个词存在于你的 prompts、docs 和 code 中，agent 会把共享语言链接到 skill，并更可靠地触发它。

寻找机会把 skills 重构为使用 leading words。一个 triad 在三处展开（**duplication**），一个 description 花一整句指向一个想法；这些段落都在请求 **collapse** 成一个 token。例如：

- “fast, deterministic, low-overhead” -> _tight_ — 一个阶段中反复表述的品质，折叠成一个预训练词（a _tight_ loop）。
- “a loop you believe in” -> _red_ — 把模糊 gate 转成二元可观察状态（循环会在 bug 上 _red_，或不会）。

你赢两次：更少 tokens，_并且_ 给 agent 一个更尖锐的钩子来挂住思考。假设每个 skill 都带着可被 leading words 淘汰的重复表述；去找它们。

## 失败模式

用这些来诊断用户可能遇到的 skill 问题。只命名失败并不算完整诊断。当失败会改变用户结果时，把它变成发生该行为处的 guardrail：

- Trigger — 可观察到的失败信号（“没有任何视角改变候选集”，而不是“头脑风暴较弱”）。
- Correction — agent 接下来必须采取的动作（“回到发散步骤”，而不是“更有创造力”）。
- Stop condition — 结束修正的条件（“找到一个有用新视角，或说明这个问题不需要发散”）。

不要给每个理论风险都加 guardrail。只有当失败可能发生、代价高，或已经被观察到时才加；否则 guardrail 本身会变成 **sprawl**。

- **Premature completion** — 当前步骤还没真正完成就结束，注意力滑向 _已经完成_。防御顺序：先打磨 completion criterion（便宜、局部）；只有当它不可避免地模糊，且你确实观察到匆忙时，才通过拆分隐藏 post-completion steps（sequence cut）。
- **Duplication** — 同一个含义出现在多个地方。它增加维护和 tokens 成本，并把该含义在梯子上的显著度膨胀到超过真实级别。
- **Sediment** — 陈旧层因为“添加让人安心、删除让人害怕”而沉积。任何没有修剪纪律的 skill 的默认命运。
- **Sprawl** — 一个 skill 就是太长，即使每行都鲜活且唯一。它伤害可读性和可维护性，并浪费 tokens。解法是梯子：把 **reference** disclosed 到 pointers 后面，并按 **branch** 或 sequence 拆分，让每条路径只携带需要的内容。
- **No-op** — 模型默认就会遵守的一行指令，所以你花 load 说了等于没说。测试是：相比默认行为，它是否改变行为？弱 leading word（例如 agent 已经基本会 thorough 时写 _be thorough_）是 no-op；修复是更强的词（_relentless_），不是另一种技术。
