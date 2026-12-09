# Yuzhang Style for Notion

**把一篇论文或一组材料，整理成一页好读、能查证的 Notion 研究笔记。** 每节讲一个问题，图和解释放在一起，关键结论能找到出处。

[看完整章节截图](#example) · [安装与试用](#quickstart) · [SKILL.md](SKILL.md) · [English](README.en.md)

<a name="example"></a>

## 真实笔记：看完一整节

我写研究笔记时，会先交代这一节在回答什么，再把图放到读者正好需要它的地方。下面是我的公开中文笔记原文，按完整章节截取。每张图单独排一行，点击可看原尺寸。

### Coding Harness：一次任务修好了，怎么把经验留给下一次？

这一整节从外环闭环图讲起，依次展开**失败归因、Memory 和 Skill、修改与回滚、回归评估**。可以顺着图里的步骤，往下读每一步在实际流程里怎么做。

[打开原文的「Harness 外环」](https://yuzhang-zhong.github.io/blog/agent-harness-coding/zh/#harness-外环根据任务结果持续改进-harness) · [看原尺寸长图](examples/coding-harness/outer-loop-chapter.webp)

<a href="examples/coding-harness/outer-loop-chapter.webp"><img src="examples/coding-harness/outer-loop-chapter.webp" width="736" alt="Coding Harness 外环章节完整截图，包含七步闭环框架图、图注，以及失败归因、维护 Memory 和 Skill、修改与回滚、回归评估四个小节。" /></a>

*闭环图为作者自绘，概念参考 [Lin et al., AHE v1](https://arxiv.org/abs/2604.25850v1)。*

### Auto-Research：自动科研的阶段怎么串起来？

这节先用一行箭头串起六个科研阶段，再用综述的 4×6 矩阵说明：每个阶段可以从哪些层面去看。图注紧贴图，方便查回论文。

[打开原文的「Auto-Research 的基本框架」](https://yuzhang-zhong.github.io/blog/agent-harness-auto-research/zh/#1-auto-research的基本框架) · [看原尺寸长图](examples/auto-research/framework-chapter.webp) · [继续读实验树示例](examples/auto-research/README.md)

<a href="examples/auto-research/framework-chapter.webp"><img src="examples/auto-research/framework-chapter.webp" width="736" alt="Auto-Research 基本框架章节完整截图，包含科研六阶段流程、综述的四层六阶段框架图、原论文署名和图注。" /></a>

*图源：[Tie et al., A Survey of AI Scientists，图 1](https://arxiv.org/abs/2510.23045)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。*

<details>
<summary>同一份材料：普通笔记和图文排版有什么区别？</summary>

拿 Coding Harness 的一个例子来看：Agent 修好了这次的报错，下次为什么还要人提醒它跑哪组测试？两版用同一段内容和同一张外环图的局部。

<p>
  <a href="examples/coding-harness/layout-plain.webp"><img src="examples/coding-harness/layout-plain.webp" width="380" alt="普通笔记：标题写主题，例子、结论和验证办法集中写完，最后放外环图和图注。" /></a>
  <a href="examples/coding-harness/layout-figure-led.webp"><img src="examples/coding-harness/layout-figure-led.webp" width="380" alt="图文笔记：标题先问下次会不会还错，橙色标出改的是找测试的流程，紧接外环第 2–4 步、图注和解释。" /></a>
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

用 [Skills CLI](https://github.com/vercel-labs/skills) 选 Claude Code、Codex 等客户端：

```bash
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

[页面结构](references/page-patterns.md) · [数字口径](references/number-scope.md) · [综述检索](references/survey-research.md) · [OSWorld 短例子](examples/osworld-note/README.md)

<img src="assets/research-note-cover.webp" width="620" alt="编辑插画：把散落的阅读材料整理成一张有图和图注的研究笔记" />

*这张是 AI 生成的插画。上面的原文截图来自公开笔记。*

</details>

[MIT](LICENSE) · [引用](CITATION.cff)。论文配图按各自标明的许可使用。
