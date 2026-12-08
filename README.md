<div align="center">

<img src="assets/icon.svg" width="96" height="96" alt="yuzhang-style-notion 图标：一页笔记，带一行高亮判断和一张图" />

# yuzhang-style-notion（论文笔记 Notion 写作 Skill）

一个给 Claude Code、Codex、Cursor、Gemini CLI 用的 Agent Skill：把论文和研究材料写成**只扫标题、图和图注也能看懂主线**的 Notion 研究笔记。适合论文精读、文献综述、技术调研和定期更新的研究系列。论文原图紧跟讲到它的那段，图注说看哪里；每个数字都能查回原文的哪一张表、哪一格。

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-37352f?style=flat-square)](SKILL.md)
[![Version 1.2.0](https://img.shields.io/badge/version-1.2.0-d9730d?style=flat-square)](CITATION.cff)
[![No runtime dependencies](https://img.shields.io/badge/runtime_deps-none-2383e2?style=flat-square)](#好知道的几件事)
[![MIT license](https://img.shields.io/badge/License-MIT-4d7c0f?style=flat-square)](LICENSE)

**[三个示例](#示例)** · [安装](#安装) · [怎么用](#怎么用) · [常见问题](#常见问题) · [Skill 指南](SKILL.md)

**简体中文** · [English](README.en.md)

</div>

## 为什么做这个

让 AI 整理论文，常拿到一份按论文罗列的摘要：每篇都是「背景、方法、结果、结论」，图堆在文末或干脆没有，「提升 64%」不说比的是谁，作者的结论和 AI 的推断混在一起。读完知道每篇讲了什么，却说不清它们共同在回答什么，也没法拿数字去和别的论文比。

这个 Skill 把同样的材料换一种排法。下面是同一篇论文（SWE-agent，NeurIPS 2024）的两种写法：

<p align="center">
  <a href="examples/before-after/"><img src="examples/before-after/assets/before-after.png" width="860" alt="同一篇 SWE-agent 论文的两种写法：左边按背景、方法、结果、结论罗列，图在文末没有图注；右边从具体场景开始，橙色判断、原图紧跟图注，数字带分母和对照组" /></a>
</p>

*两边都在本地按 Notion 排版渲染，不是 Notion 截图。左边是为了对比自拟的常见写法。[逐条看改了什么](examples/before-after/)*

<a name="示例"></a>

## 示例

每个示例都有输入提示词、完整输出和「值得看的地方」。论文图都来自 CC BY 4.0 的 arXiv 论文，用仓库里的 [裁图脚本](scripts/crop_figure.py) 按图注裁出，图注写明出处、页码和许可证。

| 01 · 论文精读（新写） | 02 · 改稿前后（改稿） | 03 · 在原页上加深（加深） |
| :---: | :---: | :---: |
| [<img src="examples/swe-agent-walkthrough/assets/preview.png" width="260" alt="SWE-agent 精读页预览：场景开头、橙色判断、论文图 1 和斜体图注" />](examples/swe-agent-walkthrough/) | [<img src="examples/before-after/assets/before-after.png" width="260" alt="改稿前后对比：左边罗列式摘要，右边按问题组织" />](examples/before-after/) | [<img src="examples/deepen-in-place/assets/preview.png" width="260" alt="加深示例预览：在原页第 3 节开头插入 3.1，讲 SWE-bench 的 2,294 道题怎么来的" />](examples/deepen-in-place/) |
| 一篇论文写成一页：3,093 行文件的场景贯穿全文；四张原图各配一个问题；一张表把摘要、引言和结果节里的四个数字对回表 1 的具体格子。<br>[完整页面](examples/swe-agent-walkthrough/page.md) · [看点](examples/swe-agent-walkthrough/) | 一段「背景 / 方法 / 结果」式的总结，改成从场景开始、数字带分母和对照组的写法，并删掉「未来可期」。<br>[改前](examples/before-after/before.md) · [改后](examples/before-after/after.md) · [改了什么](examples/before-after/) | 「把这页做深入一点」：不另开「深入版」，先列改动清单，再在第 3 节开头插入新小节，同步路标、口径表、结尾和参考文献。<br>[改动清单和插入的内容](examples/deepen-in-place/) |

还有一个不依赖论文的小例子：[一段话引出一张自制示意图](examples/figure-led-section.md)，讲的是同一条提示放在第三步还是放到最后。

## 安装

**Claude Code**

```bash
git clone https://github.com/yuzhang-zhong/yuzhang-style-notion.git ~/.claude/skills/yuzhang-style-notion
```

Windows PowerShell 里把 `~` 换成 `$HOME`。

**Codex、Cursor、Gemini CLI、GitHub Copilot 等其他客户端**：用跨客户端的 [skills](https://github.com/vercel-labs/skills) 命令行安装（需要 Node.js 22.20 或更高版本）。运行后选择装到哪个客户端；默认装进当前项目，加 `-g` 装到全局。

```bash
npx skills add yuzhang-zhong/yuzhang-style-notion
```

**不安装**：在对话里把 [SKILL.md](SKILL.md) 和要用的参考文件直接交给助手。

## 怎么用

装好后，直接对助手说。新写一页：

```text
用 yuzhang-style-notion 写一页 SWE-agent 的精读笔记。
论文图用原图截图，放在讲到它的段落后面；数字要能查回表里的哪一格。
```

几篇论文放在一页比较：

```text
用 yuzhang-style-notion 写一页「代码智能体的评测」综述，调研近一年的论文，
先说明它们共同在解决什么，再按路线分组；最后写还没解决的问题，每条都要有论文证据。
```

改已有的文章、加深、翻译：

```text
保留我原来的脉络、图和语气，只修表述。
```

```text
把这页做深入一点，再补几篇近一年的论文，直接改原页。
```

```text
逐段翻译成英文，不做摘要，图和图注的位置不变。
```

技能会先判断这是新写、改稿、加深还是翻译，再决定动多少。四种模式的区别写在 [SKILL.md](SKILL.md)。

## 一页笔记是怎么排出来的

**开头五块。** 一个具体场景 → 一句橙色高亮的判断 → 一张图 → 这页和相邻页面的区别 → 一行加粗的流程。在精读示例里，场景是「一个 3,093 行的文件，shell 一次倒出几千行」，判断是「没有换模型，换的是模型每一步看到什么」。

**讲论文的节奏。** 提出问题 → 放图 → 图注指路 → 能推出什么、推不出什么。开头的场景在各节之间反复出现，几条方法放在同一个例子上比。

**数字的口径。** 分母、预算、单次还是 best-of-N、比的是哪一个基线、版本。摘要和表对不上时照写，说明以哪个为准：

| 常见的写法 | 用这个技能 |
| --- | --- |
| 按论文顺序罗列 | 按读者的问题组织，每节回答一个不同的问题 |
| 每篇套同样的小标题 | 讲清什么出了问题、作者改了什么、证据支持到哪里 |
| 图集中在文末，或者没有图 | 图紧跟引出它的段落，图注说看哪里、出处和许可证 |
| 「解决率 12.5%」「提升 64%」 | 「286/2,294 题，单次运行，每题预算 4 美元」「300 题子集上 18.00% 对 11.00%」 |
| 结论和推断混写 | 作者报告的和自己的推算分开写，推算标出来 |
| 结尾「未来可期」 | 一个能马上跑的对照：只改哪一处，看哪个指标，什么结果会让你放弃 |

写法细节见 [页面写法细节](references/page-patterns.md) 和 [数字口径清单](references/number-scope.md)。

## 好知道的几件事

技能本身没有运行时依赖，也不会自己连接或修改 Notion。想让助手直接写进 Notion，需要客户端另外接好 Notion 连接器并给写入权限；没有连接器时，输出的 Markdown 也能放进 Obsidian、飞书文档、语雀或博客。

论文图只在许可允许时直接用：arXiv 摘要页标 CC BY、CC BY-SA 或 CC0 的，署名后可以裁图；arXiv 默认许可不等于允许转载，这时只放链接，或者按方法描述自己画一张示意图并在图注里写明。规则整理自作者长期写的研究笔记，公开版只包含通用写法和用公开论文做的示例，不含任何私人 Notion 页面。

<details>
<summary>仓库里有什么：参考文件、模板、脚本</summary>

| 文件 | 作用 |
| --- | --- |
| [SKILL.md](SKILL.md) | 新写、改稿、加深和翻译四种模式的流程，助手实际读取的入口 |
| [references/page-patterns.md](references/page-patterns.md) | 标题公式、开头五块、贯穿全文的例子、论文段落的节奏、两种图注、表格、结尾和系列总页 |
| [references/visual-execution.md](references/visual-execution.md) | 怎么选图、截图、裁剪、署名，以及许可和隐私检查（英文） |
| [references/number-scope.md](references/number-scope.md) | 分母、预算、best-of-N、计分方式、自建开发集、版本，以及摘要和正文对不上时怎么写 |
| [references/survey-research.md](references/survey-research.md) | 综述页的选题、两轮调研、证据台账、路线分组和有证据的结尾 |
| [references/notion-execution.md](references/notion-execution.md) | Notion 块写法、图片上传、在原页上加深、写完核对、定期更新一个系列 |
| [references/runbook.md](references/runbook.md) | 从输入到交付的检查顺序，附一个不连 Notion 也能做的五分钟试跑 |
| [templates/research-note.md](templates/research-note.md) | 单题笔记骨架：从一个问题写到能用的下一步 |
| [templates/topic-survey.md](templates/topic-survey.md) | 主题综述骨架：几篇论文、几条路线放在一页比较 |
| [scripts/crop_figure.py](scripts/crop_figure.py) | 按图注从论文 PDF 裁出一张图或一张表（需要 PyMuPDF），裁完仍要逐张打开检查 |
| [scripts/check_discovery.py](scripts/check_discovery.py) | 检查 [固定的搜索问法](tests/discovery_queries.json) 里的关键词是否都出现在 README、SKILL.md 和 llms.txt 里 |
| [examples/](examples/) | 上面三个示例，加一个自制示意图的小例子 |

裁图：

```bash
pip install pymupdf
python scripts/crop_figure.py paper.pdf "Figure 3" fig3.png
python scripts/crop_figure.py paper.pdf "Table 1" table1.png --caption-above
```

发布前检查可发现性：

```bash
python scripts/check_discovery.py
```

</details>

## 常见问题

### 和直接让 ChatGPT 或 Claude 总结论文有什么区别？

总结回答「每篇讲了什么」。这个技能先找出几篇论文共同在回答的问题，按问题排顺序，再给每张图分配一个要回答的问题。数字要带来源、版本和口径，AI 自己的推算和作者的结论分开写。[改稿前后的示例](examples/before-after/) 逐条列了差别。

### 一定要用 Notion 吗？

不用。写法本身是通用的，输出的 Markdown 也能放进 Obsidian、飞书文档、语雀或博客。橙色、黄色高亮和折叠块是 Notion 的原生块，换平台时换成对应的高亮和折叠语法。

### 支持哪些 AI 客户端？

能读取 `SKILL.md` 的客户端都能用，比如 Claude Code、Claude 应用、Codex、Cursor、Gemini CLI、GitHub Copilot。不支持技能的聊天窗口，可以直接把 SKILL.md 的内容贴进去。

### 会编造实验结果或数字吗？

技能要求：找不到依据的事实删掉或标为未核实；自己的推算要标出来；自制示意图必须标明是示意；没看到实际渲染，就不说做过检查。关键数字最后仍要由人对照原文核一遍。

### 论文里的图能直接放进笔记吗？

能公开访问不等于可以转载。技能要求逐张核对许可证和署名要求：arXiv 论文在摘要页看许可，CC BY、CC BY-SA、CC0 可以署名后使用；arXiv 默认许可不等于允许转载。许可不清楚时只放链接，或者根据方法描述自己画一张示意图，并在图注里写明不是原图。截图上传前还要检查姓名、ID 和内部界面。

### 能把已有的笔记写得更深入吗？

能。说「把这页做深入一点」，技能会在原页上定点插入新小节，并同步开头路标、汇总表、参考文献等所有引用到的地方，不另开「深入版」。见 [加深示例](examples/deepen-in-place/)。

### 能让它定期自动写一篇吗？

可以配合客户端的定时任务使用。[写进 Notion](references/notion-execution.md) 最后一节列了任务提示词要写清的内容：父页面和已写主题、样板页、调研深度、语言、缺少 Notion 工具时停下，以及写完后的核对和汇报。

### 能写英文笔记吗？

能。技能按你要求的语言写；翻译时逐段对应，保留图的顺序、链接和数值口径。

## 许可与引用

[MIT](LICENSE)。示例里的论文图来自各自论文，按 CC BY 4.0 署名使用，版权归原作者。在文章或项目里引用这个技能时，可以用仓库页面右侧的「Cite this repository」，信息来自 [CITATION.cff](CITATION.cff)。

## 相关项目

[Yuzhang Zhong](https://github.com/yuzhang-zhong) 的其他 Agent Skill：

- [roblox-style-video](https://github.com/yuzhang-zhong/roblox-style-video)：9:16 Roblox 风格方块角色短视频 Agent Skill，带本地 3D 预演。
- [lego-style-video](https://github.com/yuzhang-zhong/lego-style-video)：9:16 乐高风格定格积木短片 Agent Skill，带本地 3D 预演。
- [minecraft-style-video](https://github.com/yuzhang-zhong/minecraft-style-video)：9:16 Minecraft 体素角色、生物和方块短视频 Agent Skill。
- [skill-onboarding](https://github.com/yuzhang-zhong/skill-onboarding)：装完一个 Agent Skill 后，只读探查它，生成一页隐藏命令和提示词速查表。
- [API-Guard](https://github.com/yuzhang-zhong/API-Guard)：把 API key 放进系统钥匙串的零依赖命令行和 Skill，让 `.env` 里的密钥远离编程助手。
