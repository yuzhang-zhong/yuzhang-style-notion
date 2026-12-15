# Yuzhang Style for Notion

**把单篇论文精读或多篇文献综述，整理成图文对应、方便扫读的 Notion 研究笔记。** 每节围绕一个问题展开，论文图表和解释紧挨在一起，只扫标题与图注也能跟住主线，关键结论都能查回出处。

[看完整章节截图](#example) · [安装与试用](#quickstart) · [SKILL.md](SKILL.md) · [English](README.en.md)

[把论文整理成 Notion 笔记，原图应该放在哪一段？](https://yuzhang-zhong.github.io/yuzhang-style-notion/zh/)

[综述里的实验数字怎样保留口径？](https://yuzhang-zhong.github.io/yuzhang-style-notion/zh/#denominator) 将指标、分母、测试划分、基线和论文版本放在一起。例如 20 题答对 18 题是 90%，另一测试集的 90% 对应不同问题。先核对两份原始材料。

<a name="example"></a>

## 先看这两节

两张截图都是公开原文的完整小节。**想看实际怎么改流程，读 Coding；想先建立全局框架，读 Auto-Research。** 图内的小字可用「单看框架图」放大。

- [Coding Harness：怎么把一次失败变成流程改进？](#coding-chapter)
- [Auto-Research：六个科研阶段是怎么分的？](#research-chapter)

<a name="coding-chapter"></a>

### 01 · Coding Harness：一次失败，怎么改到流程上？

从闭环图上排第 **2 → 3 → 4** 步看起：找出失败原因、只改一处、再跑回归。图下有四个小节，分别讲**归因、维护 Memory 与 Skill、保存和回滚、回归评估**。

[读原文](https://yuzhang-zhong.github.io/blog/agent-harness-coding/zh/#harness-外环根据任务结果持续改进-harness) · [单看框架图](examples/coding-harness/coding-harness-loop.png) · [完整截图](examples/coding-harness/outer-loop-chapter.webp) · [手机长图](examples/coding-harness/outer-loop-chapter-mobile.webp)

<a href="examples/coding-harness/outer-loop-chapter.webp">
  <picture>
    <source media="(max-width: 600px)" srcset="examples/coding-harness/outer-loop-chapter-mobile.webp">
    <img src="examples/coding-harness/outer-loop-chapter.webp" width="141" alt="Coding 外环完整截图。闭环图之后依次是失败归因、维护 Memory 和 Skill、修改与回滚、回归评估。">
  </picture>
</a>

*闭环图为作者自绘，概念参考 [Lin et al., AHE v1](https://arxiv.org/abs/2604.25850v1)。*

<a name="research-chapter"></a>

### 02 · Auto-Research：先看这张科研流程地图

**先横着读六列**，从文献调研看到论文生成。**再竖着看其中一列**，例如「实验执行」，区分这个阶段需要的模型能力、系统方法、科研任务与应用。图注保留了论文出处。

[读原文](https://yuzhang-zhong.github.io/blog/agent-harness-auto-research/zh/#1-auto-research的基本框架) · [单看框架图](https://yuzhang-zhong.github.io/images/blog/01-survey-overview.png) · [完整截图](examples/auto-research/framework-chapter.webp) · [手机长图](examples/auto-research/framework-chapter-mobile.webp)

<a href="examples/auto-research/framework-chapter.webp">
  <picture>
    <source media="(max-width: 600px)" srcset="examples/auto-research/framework-chapter-mobile.webp">
    <a href="examples/auto-research/framework-chapter.webp"><img src="examples/auto-research/framework-chapter.webp" width="362" alt="Auto-Research 基本框架完整截图。先列出六个科研阶段，再放四层六列的原论文框架图和出处。"></a>
  </picture>
</a>

*图源：[Tie et al., A Survey of AI Scientists，图 1](https://arxiv.org/abs/2510.23045)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。[继续读实验树示例](examples/auto-research/README.md)。*

普通笔记常把图补在段尾；这里把图留在刚讲到那个问题的位置。想看同一段内容怎么排，可以展开下面的对照。

<details>
<summary>同一份材料：普通笔记和图文排版有什么区别？</summary>

拿 Coding Harness 的一个例子来看：Agent 修好了这次的报错，下次为什么还要人提醒它跑哪组测试？两版用同一段内容和同一张外环图的局部。

<p>
  <a href="examples/coding-harness/layout-plain.webp"><img src="examples/coding-harness/layout-plain.webp" width="281" alt="普通笔记：标题写主题，例子、结论和验证办法集中写完，最后放外环图和图注。" /></a>
  <a href="examples/coding-harness/layout-figure-led.webp"><img src="examples/coding-harness/layout-figure-led.webp" width="281" alt="图文笔记：标题先问下次会不会还错，橙色标出改的是找测试的流程，紧接外环第 2–4 步、图注和解释。" /></a>
</p>

普通笔记把正文讲完再贴图。图文版在讲到「外环到底改什么」时就把图放进来，图注直接指到 **定位原因 → 改一处 → 跑回归**，然后回到上面的例子。只扫标题、重点句和图注，也知道这一节在讲什么。

*上方是排版示意，不是两次模型运行的结果。[看完整 Coding 示例及图源 →](examples/coding-harness/README.md)*

</details>

## 这个 skill 会整理什么

1. **先写清读者想弄明白什么。** 一篇精读可以沿一个机制讲；读几篇论文时，按它们在解决的问题或各自的局限组织，不轮流念摘要。
2. **等读者需要图的时候再放图。** 上一段把问题立住，图注指向要看的箭头、面板或对照条件，下一段继续解释。图文相邻参考了[多媒体学习中的空间邻近原则](https://doi.org/10.1207/S15326985EP3801_6)；这是排版依据，不是这个 skill 的效果评测。
3. **结论写到证据够得着的地方。** 数字旁保留原文版本、分母和实验条件；论文所报、我自己的判断、还没跑的实验，分别写清楚。

如果已经有原稿，优先保留它的结构和语气。**加深是在原脉络里补证据；翻译是逐段对应**，图、图注和链接不挪位。

<a name="quickstart"></a>

## 安装与试用

用 GitHub CLI 或 [Skills CLI](https://github.com/vercel-labs/skills) 安装到 Claude Code、Codex、Cursor、GitHub Copilot 等客户端：

```bash
gh skill install yuzhang-zhong/yuzhang-style-notion yuzhang-style-notion
npx skills add yuzhang-zhong/yuzhang-style-notion --skill yuzhang-style-notion
```

可以先拿 [Coding 示例材料](examples/coding-harness/input.md) 试。打开材料页，或在仓库目录把它和这条提示交给助手：

```text
用 yuzhang-style-notion，把 Coding Harness 的示例材料写成一节中文笔记。
从「修好一个任务，怎么知道流程真的变好了？」讲起。
把外环图放在对应段落下面，告诉我先看哪三步，以及这张图不能证明什么。
先给 Markdown，不写入 Notion。
```

不用连 Notion 就能试；没有安装器也可以把 [SKILL.md](SKILL.md) 和材料直接交给助手。要写回 Notion，才需要连接和目标页权限。

<details>
<summary>已有笔记？这里有两条可复制的提示</summary>

**加深原稿**

```text
保留我的小节顺序、语气和已有图片。在最需要补证据的那一节，加一篇确实回答了这个问题的论文。
补完检查前面的导读、图注和参考文献是否还对得上。不要另开一页。
```

**逐段翻译**

```text
逐段翻译成英文，不做摘要。标题、图与段落的关系、图注、链接和数字都保留。
遇到原文含义不确定的地方先标出，不自行补结论。
```

</details>

## 模板与手册

- **从空白开始：** [单篇笔记](templates/research-note.md) · [主题综述](templates/topic-survey.md)
- **写完自己核一遍：** [证据复核](references/evidence-pass.md) · [配图与署名](references/visual-execution.md) · [验收清单](references/runbook.md)
- **写进 Notion：** [原生块、图片和写入后检查](references/notion-execution.md)

<details>
<summary>更多参考</summary>

[页面结构](references/page-patterns.md) · [数字口径](references/number-scope.md) · [综述检索](references/survey-research.md) · [OSWorld 短例子](examples/osworld-note/README.md) · [更多示例](examples/README.md) · [按图注裁论文图](scripts/crop_figure.py)

<a href="assets/research-note-cover.webp"><img src="assets/research-note-cover.webp" width="610" alt="编辑插画：把散落的阅读材料整理成一张有图和图注的研究笔记" /></a>

*这张是 AI 生成的插画。上面的原文截图来自公开笔记。*

</details>

<details>
<summary>English overview & common scenarios</summary>

`yuzhang-style-notion` is an open-source Agent Skill and academic paper walkthrough skill for Claude Code, Codex, Cursor, and GitHub Copilot that writes, revises, deepens, and translates figure-led Notion research notes, Notion paper notes, skimmable paper walkthroughs, PDF reading briefs, and multi-paper literature review pages without abstract paraphrasing (ideal when you want to "turn arXiv paper into skimmable Notion walkthrough" sections with every number denominator, baseline, evaluation split, and figure license preserved).

- **Inline figure placement & license-gated PDF figure extraction:** Convert an arXiv paper into Notion notes with inline figures so you don't have to scroll to the bottom to find each figure. Use the Claude Code or Codex research figure placement workflow for walking through a paper figure by figure: walk through the architecture figure or summarize the method diagram before explaining the equations or training loss so readers have something visual to follow, place the original ablation plot or put the table right next to or beside the claim and headline result it supports, summarize paper limitations with figures, and keep Notion source links and page citations stable when moving figures from PDF to Notion. When a paper carries a permissive license (`CC BY`, `CC BY-SA`, or `CC0`), optional `scripts/crop_figure.py` (PyMuPDF) handles paper figure extraction so you recover axes, legend, and missing captions on arXiv PDF graphs when extracting a PDF figure while keeping labels readable when it crops a multi-panel figure (for arXiv default licenses, link to the source page or draw a labeled schematic instead).
- **Benchmark denominator audit, ablation separation, and preprint comparison matrix:** Run a structured benchmark denominator audit to compare denominators in evaluation tables, check benchmark scores across splits (for instance, when two papers both report ninety percent accuracy, check whether two accuracy scores use the same test split and tested on the same examples), separate baseline and ablation results into a clear Notion ablation summary, link a claimed improvement back to the exact baseline row and source page, identify when a table mixes percentages, percentage points, relative gain, and absolute counts, and find which tasks count toward a reported benchmark average. Across preprints and multi-paper surveys, build a preprint comparison matrix that groups papers by the question they answer rather than by publication date, comparing methods without flattening differences: compare three papers to tell where they disagree on what counts as a successful trial, avoid inflated benchmark comparison claims, and compare preprint revisions when sample count, denominator, or baseline changes between versions (such as when a new preprint reports a bigger percentage gain since version one).
- **Lab meeting & ten-minute journal club briefs:** Only have ten minutes before journal club or need Cursor to generate lab meeting notes with figure references? Generate a skimmable Notion brief in ten minutes that picks the essential figures to read, explains why each figure matters, separates author claims from your own notes, and shows what an ablation actually proves rather than repeating the abstract (key numbers should still be spot-checked against the source PDF by a person).
- **中文常见场景与论文精读问答（方法图走读、分母核对与综述对比）：**
  - **图文紧邻、插图提取与组会十分钟导读：** 作为适配 Claude Code、Codex、Cursor 论文精读技能与 Copilot 论文对比分析技能的写作工作流，支持把 arXiv 论文转成 Notion 笔记且每条研究结论旁边放原图（避免 Notion 论文笔记图片堆在最后一节，告别论文摘要别照抄的图文笔记）。针对开放许可论文，支持从 PDF 提取架构图写可扫读的研究笔记与论文插图提取（论文图表裁剪保留图例、提取多面板论文图时保留子图标号和图注，修复 arXiv PDF 图注丢失导入，并记录论文图片对应来源页码）。提供 Notion 方法图优先走读模板（先讲方法图再讲训练目标的精读笔记、方法图走读与消融图解读），适合 Codex 组会论文阅读笔记或组会十分钟快速看完论文关键图和实验局限：例如“我不是这个方向的，能不能从论文第一张图讲起，顺便标出哪些术语是看懂这张图必须知道的？”或“我想把这篇论文发给实验室的新同学，你能不能挑一张图配个导读，让他知道先看哪部分？”，以及“能把这篇论文整理成 Notion 笔记吗，我想看结论的时候旁边就是对应的原图。”
  - **评测分母核对、消融分开与预印本版本差异：** 内置基准结果口径检查与评测分母核对，支持消融实验与主结果分开写笔记（把论文消融表放到对应论点旁并标页码，解决“我想把消融表放在对应结论旁边，还希望同事能点回论文原页，有没有方便一点的写法？”），核对评测准确率分母不一致、两篇论文的准确率是否用同一测试集核对、基准测试集划分对不上查证、benchmark 提升幅度相对值与绝对值区分、论文结果表百分点与相对涨幅混写怎么校验、验证论文报告的通过率是否排除了超时样本，以及评测平均分是否包含所有子任务怎么从附录查（例如“论文里好几个子任务都报了分数，能看一下总分到底是按任务平均还是按所有样本算的吗？”、“这个方法在小数据集上分数最高，但论文只写了平均分，笔记里怎么交代这个比较的局限？”、“论文里有一张图把误差条画得特别小，放到笔记里的时候能帮我标一下误差条到底代表什么吗？”）。面对预印本版本差异，也能处理预印本新旧版本样本数变了怎么核对提升幅度（如“新版本说效果提升更大了，能帮我翻一下附录看看它是不是换了基线或者少算了一些样本？”）。
  - **多篇论文横向对比与作者主张区分：** 支持 Notion 多篇论文综述横向对比与论文对比矩阵，让 Notion 文献综述按研究问题分组顺便对比方法差异，用 Codex 对照三篇论文的评测口径和基线，并在多篇论文复现笔记中区分作者主张和自己判断：无论想问“能把这几篇论文里看起来互相矛盾的结论单独整理一节吗，我想知道差异是不是实验条件造成的”，还是“能不能帮我分清哪些说法是作者声称的，哪些是数据真能支持的，免得我写进综述时混在一起？”，都能在同一套证据核对流程下整理清楚。

Full English guide: Read [README.en.md](README.en.md).

</details>

[MIT](LICENSE) · [引用](CITATION.cff)。论文配图按各自标明的许可使用。
