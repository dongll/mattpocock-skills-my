# Glossary — Building Great Skills

这是“什么让 skill 变好”的领域模型。skill 的存在，是为了从随机系统中榨出确定性；根本美德是 **Predictability（可预测性）**，下面每个术语都是作用于它的杠杆。这是 [`writing-great-skills`](SKILL.md) disclosed 出来的参考资料。

术语按轴分组：**Invocation**（skill 如何被触达）、**Information Hierarchy**（内容如何安排）、**Steering**（如何塑造 agent 运行时行为）、**Pruning**（如何保持精简）。每个 **failure mode** 都放在能治疗它的杠杆旁边，并标注 _failure mode_。

任何定义中的 **加粗术语** 本身也在本术语表中定义；按标题查找。

## Predictability

skill 让 agent 每次运行时以同样 _方式_ 行动的程度，也就是同样的过程，而不是同样的输出（brainstorming skill 应该 _可预测地_ 发散；tokens 会变化，行为不会）。这是其他所有术语服务的根本美德；成本和可维护性都是它的症状，而不是竞争目标。

_避免_：consistency、reliability、robustness、output-determinism

## Invocation

skill 如何被触达，以及该选择要支付的两种 load。

### Model-Invoked

保留 **description** 字段的 skill，因此 agent 能看到它并自主触发；人类仍然可以输入它的名字，所以 model-invocation 总是 _包含_ 用户触达。不存在 model-only 状态：description 只会 _增加_ agent 发现能力，不会移除人类调用能力。它为可发现性支付每轮永久的 **context load**。其他 skills 也能触达它，因为让 agent 可发现的 description 也让它可调用。内容全是 **reference** 的 model-invoked skill 也是共享 reference 的一种归宿：另一个 skill 可以调用它，所以多个 skills 需要的 reference 可以住在一个地方。只有当 agent 必须自己触达该 skill 时，才选择 model-invocation；如果它只会手动触发，就去掉 description，不付 context load。

_避免_：ability、tool、capability

### User-Invoked

description 被剥离的 skill：对 agent 不可见，只能由人类输入名字触达（user-_only_；而 **model-invoked** 是 user-_and-agent_）。它用零 **context load** 换取失去 agent 可发现性。因为没有 description，除了人类没有任何东西能触发它；其他 skill 也不能调用它。

_避免_：procedure、workflow、command

### Description

skill 的机器可读触发器，也是 **model-invoked** skill 被迫始终加载的那个 **context pointer**。它的存在本身就是 invocation 轴：保留它，skill 就是 model-invoked（且其他 skills 可触达）；删除它，skill 就是 **user-invoked**，只能由人类触达。它是 model-invoked skill 的 **context load** 来源。

_避免_：frontmatter、summary

### Context Pointer

agent 上下文中保存的一段引用：它命名某个上下文外材料，并编码触达该材料的条件。**description** 是顶层 context pointer（上下文窗口 → skill）；指向 disclosed 文件的 pointer 是下一层的同一对象。决定 agent _何时_ 触达以及 _多可靠_ 的，是它的措辞，而不是目标。必须加载的材料如果藏在措辞很弱的 pointer 后，就是一个 variance bug：先修 pointer 措辞；只有措辞变强仍失败时，才把材料内联回来。

_避免_：link、reference、import

### Context Load

**model-invoked** skill 对 agent 上下文窗口施加的成本：它的 **description** 始终加载，消耗 tokens 和注意力。**user-invoked** skills 通过没有 description 逃开它；它也是拆分更多 model-invoked skills 的刹车。

_避免_：token cost、context bloat

### Cognitive Load

**user-invoked** skill 对人类施加的成本：他们必须在脑中记住有哪些 skills，以及何时使用每一个（人类就是索引）。**model-invocation** 通过 agent 可发现性移除这个成本；它也是拆分更多 user-invoked skills 的刹车。这不是要最小化的成本：它是人类能动性的价格，也是某些 skills 保持 user-invoked 的原因。在需要人类判断的地方花它；在不需要的地方移除它。

_避免_：human index、burden、overhead

### Router Skill

一个 **user-invoked** skill，职责是指向你的其他 user-invoked skills：列出每个以及何时使用它，让人类只需记住一个 skill，而不是许多个。它只能提示，不能触发它们：user-invoked skills 没有 **description**，除了人类没有任何东西能触达它们。当 user-invoked skills 增多时，它是 **cognitive load** 的解药。

_避免_：dispatcher、menu、registry、index、router procedure

### Granularity

你把 skills 切得多细。更细的划分会消耗两种 load 之一：更多 **model-invoked** skills 消耗 **context load**（更多 description 挤占窗口、争夺注意力）；更多 **user-invoked** skills 消耗 **cognitive load**（人类要记住并触达更多）。两种切法指导划分。按 **invocation**：当你有一个不同的 **leading word** 可以触发它，而且这个触发词确实出现在你的 prompts 中，就拆出一个 model-invoked skill。按 **sequence**：当一串 **steps** 中某一步的 **post-completion steps** 需要隐藏时拆分，因为把该步骤隔离在自己的上下文中会清空后续内容。也要警惕反向操作：合并序列会让每一步看到后续步骤，诱发 premature completion。

_避免_：chunking、modularity

## Information Hierarchy

skill 内容如何安排，以及每段内容位于梯子上的哪一层。

### Information Hierarchy

skill 内容按 agent 对它的即时需求程度排序形成的单一梯子，由两种切分产生：在文件内还是 pointer 后面，以及 step 还是 reference。层级是：

- **Steps** — 文件内，主层级
- **Reference**，文件内 — 次级
- **Reference**，disclosed — 位于 **context pointer** 后

没有 **steps** 的 skill 只使用后两层；这经常是合法的扁平同级集合（例如 review 的所有规则位于同一层），是好安排，不是坏味道。这个层级独立于 invocation：无论 skill 是 model-invoked 还是 user-invoked，它都可以全是 steps、全是 reference，或两者都有。当 skill 有 steps 时，本应 disclosed 的文件内 reference 会埋住 steps，让注意到它们变成掷硬币；这是 variance 杠杆，不只是可读性问题。保持梯子顶部清晰；尽可能把能下推的东西往下推。

_避免_：structure、organization、layout

### Steps

agent 执行的有序行动；当 skill 有 steps 时，它们是内容的主层级，也是最值得留在 `SKILL.md` 中的部分。不是每个 skill 都有 steps：skill 可以全是 steps（`tdd`）、全是 **reference**（review），或两者都有，这与 invocation 无关。每个 step 都以 **completion criterion** 结束，清晰或模糊。

_避免_：workflow、instructions、choreography

### Reference

agent 按需查阅的材料：定义、事实、参数、示例、条件性指令。当 skill 有 **steps** 时，它次于 steps；当 skill 没有 steps 时，它就是全部内容；它也可以完全位于 skill 外部，见 **External Reference**。它通过 **context pointers** 触达，是 **progressive disclosure** 的首要候选。

_避免_：supporting material、docs、background

### External Reference

位于 skill 系统之外的 **reference**：普通文件，没有 **description**，没有 **steps**，不可调用，但任何 skill 都能指向它。它适合承载不需要自行触发的共享 reference；也是两个 **user-invoked** skills 唯一能共享的家，因为二者都没有 description，无法互相触发。

_避免_：doc、resource、knowledge base

### Progressive Disclosure

把 **reference** 沿梯子下移：移出 `SKILL.md`，放到 **context pointer** 后面，让顶部保持清晰。它首先不是 token 优化；它是保护 **information hierarchy** 的方式。它由 **branching** 授权：只被某些 branches 需要的内容 disclosed；每条路径都需要的内容内联。如果 must-have 材料所在 pointer 触发不可靠，先强化 pointer 措辞，只有仍失败时才拉回内联。

_避免_：lazy loading、chunking

### Co-location

把 agent 同时需要的材料放在同一处：一个概念的定义、规则和注意事项放在同一标题下，而不是散落全文件。这样读取一部分时，它的邻居也会被带入。它是 **Information Hierarchy** 的文件内伙伴：hierarchy 决定一段内容 _向下放多远_；co-location 决定到达那里后 _和什么放在一起_。reference 正文没有固定正确格式；测试标准是 skill 是否像为 agent 写的文档。分组材料常能做到这一点，散落材料做不到。它不同于 **Duplication**：duplication 是一个含义重复在两处；散落是一个含义碎成多片分布在多处。

_避免_：grouping、clustering、cohesion

### Sprawl

_Failure mode._ skill 单纯太长，也就是 `SKILL.md` 行数太多，不取决于这些行是否陈旧或重复。即使全是活内容、全都唯一，skill 也可能 sprawl。它消耗可读性（agent 在行动前要跋涉更多内容，注意力在多余内容中变薄）、可维护性（每多一行就多一行需要保持 **relevant**），以及 tokens。解法是 **information hierarchy**：把 **reference** 推到 **context pointers** 后面，并按 **branch** 或 sequence 拆分，让每条路径只携带所需内容。它不同于 **sediment**（陈旧累积造成的长度）和 **duplication**（重复含义造成的长度）；sprawl 是长度本身，无论来源。

_避免_：bloat、length、size、verbosity

## Steering

把 agent 运行时行为塑造成 **Predictability** 的杠杆。

### Branch

skill 可被调用的一种不同方式，也就是它处理的一个 case；因此不同运行会走过 skill 的不同路径。多步骤 skill 可能有许多 branches；线性 skill 没有 branch。

_避免_：path、case、fork

### Leading Word

一个紧凑概念，也叫 _Leitwort_，已经存在于模型预训练中，agent 运行 skill 时会用它思考。它用最少 tokens 编码一个行为原则，调用模型已有先验（例如 _lesson_、_proximal zone of development_、_fog of war_、_tracer bullets_）。它重复为一个 token，而不是一句话，在 skill 中累积分布式定义，并锚定一整片行为。自造词也可行，只要定义清楚；但自造词招募不了先验，你要用定义 tokens 购买预训练词免费给你的东西。优先使用已有词。

leading word 服务 **predictability** 两次。在正文中，它锚定 **execution**：每次概念出现时，agent 都会抓取相同行为；在扁平 reference 中，它会把注意力聚焦到一类要找的东西上，让每次运行都招募正确检查。在 **description** 中，它锚定 **invocation**：而且不只在 skill 内部；当同一个词存在于你的 prompts、docs 和 codebase 中，agent 会把共享语言链接到 skill，并更可靠地触发它。用你真正希望触发 skill 时会使用的 leading words 来写 description。

_避免_：keyword、term、motif

### Completion Criterion

告诉 agent 一个工作单元完成的条件，也就是它用来判断的目标。两个属性让它成为杠杆，而不只是质量标准。它的 **clarity**（agent 能否区分完成/未完成？）抵抗 **premature completion**；模糊边界（“理解已经达成”）会让 agent 宣称完成并滑到下一步。这个轴需要 _steps_ 才起作用，因为 premature completion 是步骤之间的失败。它的 **demand**（要求多少）设定 **legwork**；“每个修改过的模型都 accounted for” 会强迫彻底工作，而 “产出变更列表” 不会。这个轴 _不_ 依赖 step：它也能约束扁平 reference，这就是没有 steps 的 skill 也能拥有穷尽门槛（“每条规则都应用”）的方式。最强标准既可检查又穷尽。

_避免_：done condition、exit condition、stopping rule

### Legwork

agent 在单个 step 内部幕后做的工作：读文件、探索代码库、改动、挖出所需内容，而不是把工作丢给用户。它位于 step 结构之下：不会写成自己的 step，而是潜伏在措辞里，由 agent 而不是 skill 控制。它是 **post-completion steps** 跨步骤牵引的 step 内对应物。它由 **leading word**（_comprehensive_、_thorough_）或要求穷尽的 **completion criterion** 提升；也包括作用于扁平 reference 的 demand 轴，这会驱动纯 reference skill 覆盖所有层级。当缺少 demand，或 **premature completion** 截断 step 时，legwork 会变薄。

_避免_：scope、effort、diligence、coverage

### Post-Completion Steps

当前 step 后面的 **steps**。它们可见时会把 agent 往 **premature completion** 拉；看到越多，牵引越强。防御是通过拆分步骤序列来隐藏它们。

_避免_：horizon、fog of war、lookahead

### Premature Completion

_Failure mode._ 当前 step 还没真正完成就结束，因为 agent 的注意力滑向“完成了”而不是工作本身。这是步骤之间的失败：它需要 **steps** 才会发生；没有 steps 的 skill 早停不是 premature completion，而是在 unmet demand 下的薄 **legwork**。它是两股力量的拉锯：可见的 **post-completion steps**（向前拉）与 **completion criterion** 的 clarity（抵抗；清晰、可检查的门槛能撑住，模糊门槛会让步）。模糊是必要条件：清晰边界无论后续步骤有多少可见，都能抵抗牵引，所以不匆忙的 step 不需要防御。对确实匆忙的 step 有两个杠杆，但按顺序使用：**先打磨边界**，因为它局部且便宜。只有当 criterion 不可避免地模糊，且你实际观察到匆忙时，才 **隐藏后续 steps**；而隐藏只在真正的上下文边界上有效（user-invoked hand-off 或 subagent dispatch；内联 model-invoked 调用仍让后续 steps 留在上下文中，不会清空）。premature completion 是 thin legwork 的一种原因，但二者不同：即使 step 运行到完整完成，legwork 也可能很薄。

_避免_：premature closure、the rush、rushing、shortcutting

## Pruning

保持 skill 精简；每种 remedy 都配对一个它治疗的 failure。

### Single Source of Truth

理想状态：每个含义只存在于一个权威位置，因此修改 skill 行为只需要改一处。**Duplication** 是对它的违反。

_避免_：home、canonical location

### Duplication

_Failure mode._ 同一个含义有不止一个 **single source of truth**。它增加维护成本（改一处也必须改其他处）、token 成本，并膨胀显著度：重复会把一个含义在梯子上的权重抬到超过真实级别。它是 **leading word** 的意外反面；leading word 有意重复 token 来提高注意力，而不是重复含义。

_避免_：repetition、redundancy

### Relevance

一行内容是否仍然支撑 skill 要做的事，这是决定保留什么的镜头。一行失去 relevance 的原因可能是它从未支撑任务（纯解释，或应 disclosed 的 **branch**），也可能是它过期：随着它描述的行为或世界变化而漂移。短 skill 更容易保持 relevant，因为每一行检查成本更低。它不同于 **no-op**：relevance 问一行是否与任务有关，而不是它是否改变行为。

_避免_：load-bearing、staleness、freshness

### Sediment

_Failure mode._ 陈旧内容层沉积在 skill 中并从未清理，因为添加感觉安全，删除感觉冒险；于是过期且不相关的行积累起来，你必须向下钻芯才能找到仍然活着的内容。任何没有修剪纪律的 skill 的默认命运；它是 **relevance** 的缓慢侵蚀，不同于 **duplication** 的重复含义。

_避免_：accretion、bloat、cruft、rot

### No-Op

_Failure mode._ 一条不改变任何行为的指令，因为模型默认就会这么做；你花 load 告诉 agent 它本来就会做的事。测试是：相比默认行为，这一行是否改变行为？一行可以完全 **relevant**，但仍然是 no-op。让 **leading word** 免费的同一组先验，也让 no-op 毫无价值。

leading word 是一种 _技术_；No-Op 是对一行的 _判决_，二者会交叉。弱到不能胜过默认行为的 leading word 是 no-op（当 agent 已经基本会 thorough 时写 _be thorough_）；修复是一个能通过判决的更强词（_relentless_），而不是换一种技术。所以 No-Op 测试，也就是“它是否相对默认行为改变了行为？”，也是评估 leading word 是否值得重复的方式。这是相对模型的，不是相对读者的：两个人争论某行是否 no-op，其实是在争论默认行为；靠运行 skill 来解决，不靠辩论。

_避免_：redundant instruction、restating the obvious、belaboring
