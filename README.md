# Yuzhang Style for Notion

一个写研究笔记的 Agent Skill：**沿着一个问题讲清楚，把论文图放在读者正好需要它的地方。** 适合论文精读、主题综述，也能在原有笔记上补内容或做逐段翻译。

[看例子](#example) · [安装与试用](#quickstart) · [SKILL.md](SKILL.md) · [English](README.en.md)

<a name="example"></a>

## 先看一个实际例子

这是我的 [Auto-Research Harness 中文笔记](https://yuzhang-zhong.github.io/blog/agent-harness-auto-research/zh/#a-%E6%A0%91%E6%90%9C%E7%B4%A2ai-scientist-v2)里讲树搜索的一段。写到实验执行，我想弄清的是：**一轮实验报错后，系统是从头重跑，还是只修出问题的那条分支？**

[![Auto-Research Harness 公开中文版的真实截图：上面一段话解释为什么实验会分叉，下面紧跟 AI Scientist-v2 的四阶段树搜索图和来源](examples/auto-research/public-notes-crop.jpg)](examples/auto-research/README.md)

*截自原笔记的公开网页版。读图先看右下角：可运行的节点可以继续改进，报错的节点进入调试。图源：Yamada et al.，[AI Scientist-v2 v1，图 2](https://arxiv.org/html/2504.08066v1#S3.F2)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。*

[读这一节的完整示例（附原图和试用材料） →](examples/auto-research/README.md) · [再看一篇：OSWorld 怎么确认任务做完了？](examples/osworld-note/README.md) · [更多示例：SWE-agent 精读、改稿前后、在原页上加深](examples/README.md)

## 用它写什么

| 你手上有 | 这个 skill 会怎么处理 |
| --- | --- |
| 一篇论文或几篇相关工作 | 先找读者想搞明白的问题。精读沿着机制讲；综述看几条路线分别解决了什么。 |
| 一页已经写好的 Notion 笔记 | 接着原来的脉络改稿、补论文、补图，同步更新前后的引用，不另起一页。 |
| 一篇要翻译的中文或英文笔记 | 逐段翻译，不压成摘要，保留原图、图注、链接和原来的对应关系。 |

写法只有一个主线：**提问 → 放图 → 告诉读者看哪 → 解释能得出什么。** 数值要能查回原文，研究结果、自己的判断和还没做的实验分开写。图文放在一起借鉴了[多媒体学习中的空间邻近原则](https://doi.org/10.1207/S15326985EP3801_6)，是排版上的取舍，并不代表这个 skill 已经经过阅读效果实验。

<a name="quickstart"></a>

## 安装与试用

用 [Skills CLI](https://github.com/vercel-labs/skills) 选你的客户端：

```bash
npx skills add yuzhang-zhong/yuzhang-style-notion --skill yuzhang-style-notion
```

安装后可以直接给助手下面这段。试用材料在[这里](examples/auto-research/input.md)，不需要连接 Notion：

```text
用 yuzhang-style-notion 和 examples/auto-research/input.md，
写一节中文笔记：一次实验失败之后，AI Scientist-v2 会怎么继续？
用配套的论文图 2，图注告诉我看哪里。只输出 Markdown，不改 Notion。
```

如果没有安装器，把 [SKILL.md](SKILL.md) 连同材料直接交给助手也行。想写回 Notion，需要另有连接和目标页的编辑权限。

## 想继续用

- **准备材料：** [单篇精读模板](templates/research-note.md) · [主题综述模板](templates/topic-survey.md)
- **检查质量：** [怎么做证据复核](references/evidence-pass.md) · [从输入到验收](references/runbook.md) · [怎么选图和署名](references/visual-execution.md)
- **写进 Notion：** [原生块、图片和写入后检查](references/notion-execution.md)

<details>
<summary>更多写法和素材说明</summary>

[页面结构](references/page-patterns.md) · [数字口径](references/number-scope.md) · [综述检索](references/survey-research.md) · [无论文材料的短示例](examples/figure-led-section.md) · [按图注裁论文图的脚本](scripts/crop_figure.py)

<img src="assets/research-note-cover.webp" width="720" alt="编辑插画：散落的阅读材料整理为一张有图和图注的笔记页" />

*这张是 AI 生成的编辑插画，不是 Notion 截图或实验结果。上方示例是公开网页的真实截图。*

</details>

[MIT](LICENSE) · [引用](CITATION.cff)。示例中的论文图按图注标明的许可使用。
