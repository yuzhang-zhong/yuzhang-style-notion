# Yuzhang Style for Notion

一个整理研究笔记的 Agent Skill。把论文、图和零散想法写成一篇**扫一遍标题、图和图注就知道在讲什么，细读还能查回原文**的笔记。

[看笔记示例](#example) · [安装与试用](#quickstart) · [SKILL.md](SKILL.md) · [English](README.en.md)

<a name="example"></a>

## 笔记示例

### 01 · Coding Agent Harness：这次修好了，下次还会错吗？

修好一个 bug，是把这次任务完成；如果几次任务都在同一个环节失败，可能该改的是 Agent 找文件、拿上下文或者做验证的方式。这里用「任务内环」和「Harness 外环」把两件事拆开讲。

<a href="examples/coding-harness/README.md"><img src="examples/coding-harness/public-notes-crop.jpg" width="540" alt="Coding 笔记公开中文版的截图：作者自绘外环，从失败归因、最小修改和回归验证，到观测结果并决定推广或回滚" /></a>

**读图先看第 2 → 4 步：** 找到哪个环节反复出错，只改那一处，再跑原先失败的任务和原来能过的任务。**一题修好，不代表整套流程变好了。** 图为作者自绘，参考 [Lin et al., AHE v1](https://arxiv.org/abs/2604.25850v1)。

[看完整示例与原图](examples/coding-harness/README.md) · [读中文原文](https://yuzhang-zhong.github.io/blog/agent-harness-coding/zh/#harness-%E5%A4%96%E7%8E%AF%E6%A0%B9%E6%8D%AE%E4%BB%BB%E5%8A%A1%E7%BB%93%E6%9E%9C%E6%8C%81%E7%BB%AD%E6%94%B9%E8%BF%9B-harness)

### 02 · Auto-Research Harness：实验报错后，下一步怎么走？

读 AI Scientist-v2 时，先问一个具体问题：一轮实验报错以后，是从头重跑，还是接着修那条分支？有了这个问题，四阶段的树搜索图就有了读法。

<a href="examples/auto-research/README.md"><img src="examples/auto-research/public-notes-crop.jpg" width="540" alt="Auto-Research 笔记公开中文版的截图：一段文字引出论文图 2，右下图例区分 refinement 和 debugging" /></a>

**读图先看右下角：** 能跑通的节点可以继续改进，报错的节点可以进入调试。这张图解释的是搜索怎么组织，不是性能结果。图源：[Yamada et al., v1，图 2](https://arxiv.org/html/2504.08066v1#S3.F2)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。

[看完整示例与原图](examples/auto-research/README.md) · [读中文原文](https://yuzhang-zhong.github.io/blog/agent-harness-auto-research/zh/#a-%E6%A0%91%E6%90%9C%E7%B4%A2ai-scientist-v2)

两张截图都取自我的公开笔记网页版，只截了正文相关部分。另有一篇短例子：[OSWorld 怎么确认 Agent 真做完了？](examples/osworld-note/README.md)。更多示例：[SWE-agent 精读、改稿前后、在原页上加深](examples/README.md)。

## 它怎么整理一页笔记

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

[页面结构](references/page-patterns.md) · [数字口径](references/number-scope.md) · [综述检索](references/survey-research.md) · [无论文材料的短例子](examples/figure-led-section.md) · [按图注裁论文图的脚本](scripts/crop_figure.py)

<img src="assets/research-note-cover.webp" width="620" alt="编辑插画：把散落的阅读材料整理成一张有图和图注的研究笔记" />

*这张是 AI 生成的插画。上面的两张示例是公开笔记截图。*

</details>

[MIT](LICENSE) · [引用](CITATION.cff)。论文配图按各自标明的许可使用。
