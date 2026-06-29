# HTML 报告格式

架构 review 渲染为操作系统临时目录中的一个自包含 HTML 文件。Tailwind 和 Mermaid 都来自 CDN。Mermaid 可靠处理图形关系；手写 div 和内联 SVG 处理更编辑化的视觉（质量图、剖面图）。两者混合使用；不要什么都依赖 Mermaid，否则会显得泛化。

## 脚手架

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Architecture review — {{repo name}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      /* small custom layer for things Tailwind doesn't cover cleanly:
         dashed seam lines, hand-drawn-feeling arrow heads, etc. */
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

## Header

仓库名、日期，以及紧凑图例：实线框 = module，虚线 = seam，红色箭头 = leakage，粗深色框 = deep module。不要介绍段落，直接进入候选。

## 候选卡片

图承担主要表达。文字要少、直白，并自然使用 `/codebase-design` skill 的术语。

每个候选是一个 `<article>`：

- **Title** — 短标题，命名这次深化（例如 “Collapse the Order intake pipeline”）。
- **Badge row** — 推荐强度（`Strong` = emerald，`Worth exploring` = amber，`Speculative` = slate），以及依赖类别标签（`in-process`、`local-substitutable`、`ports & adapters`、`mock`）。
- **Files** — 等宽列表，`font-mono text-sm`。
- **Before / After diagram** — 核心内容。两列并排。见下方模式。
- **Problem** — 一句话。哪里疼。
- **Solution** — 一句话。改变什么。
- **Wins** — bullets，每条不超过 6 个词。例如 “Tests hit one interface”、“Pricing logic stops leaking”、“Delete 4 shallow wrappers”。
- **ADR callout**（如适用）— amber 色提示框中的一行。

不要写成段落解释。如果一个图需要段落才能看懂，重画图。

## 图形模式

选择适合候选的模式。混合使用。不要让每张图看起来都一样；变化本身就是重点的一部分。

### Mermaid graph（依赖/调用流的主力）

当重点是 “X 调 Y，Y 调 Z，看这里有多乱” 时，用 Mermaid `flowchart` 或 `graph`。外面包一个 Tailwind 风格卡片，避免它像空降进来。用 classDef 给泄漏边染红，给深模块染深色。Sequence diagram 适合表达 “before：6 次往返；after：1 次”。

```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[OrderHandler] --> B[OrderValidator]
      B --> C[OrderRepo]
      C -.leak.-> D[PricingClient]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```

### 手写 boxes-and-arrows（当 Mermaid 布局和你打架时）

模块用带边框和标签的 `<div>`。箭头用内联 SVG `<line>` 或 `<path>`，绝对定位到一个 relative 容器上。当你想让 “after” 图像一个带粗边框的深模块，并在内部灰显已经内化的调用时，选择这种方式；Mermaid 很难渲染出正确重量。

### Cross-section（适合层层浅薄）

用水平堆叠带（`h-12 border-l-4`）展示一次调用穿过的层。Before：6 个什么都没做的薄层。After：1 个粗带，标注合并后的职责。

### Mass diagram（适合“接口几乎和实现一样宽”）

每个模块两个矩形：一个表示接口表面积，一个表示实现。Before：接口矩形几乎和实现矩形一样高（浅）。After：接口矩形短，实现矩形高（深）。

### Call-graph collapse

Before：函数调用树渲染为嵌套框。After：同一棵树折叠成一个框，把现在已成为内部细节的调用以淡色显示在里面。

## 样式指导

- 偏编辑化，不要企业仪表盘风。留足空白。标题可选衬线字体（`font-serif` 和 stone/slate 搭配不错）。
- 克制用色：一个强调色（emerald 或 indigo），加上红色表示泄漏、amber 表示警告。
- 图高度约 320px，让 before/after 并排时无需滚动也舒适。
- 图里的模块标签使用 `text-xs uppercase tracking-wider`，它们应像示意图，而不是 UI。
- 只有 Tailwind CDN 和 Mermaid ESM import 两段脚本。除此之外报告是静态的；没有应用代码，除了 Mermaid 自己渲染外没有交互。

## Top recommendation 小节

一张更大的卡片。候选名称、为什么的一句话、链接到对应卡片的 anchor。就这些。

## 语气

英文要直白、简洁；但架构名词和动词必须来自 `/codebase-design` skill。简洁不是漂移的借口。

**精确使用：** module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality.

**不要替换成：** component, service, unit（当你指 module 时） · API, signature（当你指 interface 时） · boundary（当你指 seam 时） · layer, wrapper（当你指 module 时）。

**符合风格的表达：**

- “Order intake module is shallow — interface nearly matches the implementation.”
- “Pricing leaks across the seam.”
- “Deepen: one interface, one place to test.”
- “Two adapters justify the seam: HTTP in prod, in-memory in tests.”

**Wins bullets** 要用术语表里的词命名收益：_"locality: bugs concentrate in one module"_、_"leverage: one interface, N call sites"_、_"interface shrinks; implementation absorbs the wrappers"_。不要写 _"easier to maintain"_ 或 _"cleaner code"_；这些词不在术语表里，没有资格占位置。

不要犹豫，不要铺垫，不要写 “it's worth noting that…”。能变成 bullet 的句子就变成 bullet。能删掉的 bullet 就删掉。如果某个词不在 `/codebase-design` 术语表里，先找一个术语表里的词，再考虑发明新词。
