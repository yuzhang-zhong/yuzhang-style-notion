<div align="center">

<img src="assets/icon.svg" width="96" height="96" alt="yuzhang-style-notion icon: a note page with one highlighted judgment and a figure" />

# yuzhang-style-notion: a Notion research-note Agent Skill

An Agent Skill for Claude Code, Codex, Cursor, and Gemini CLI that turns papers and research material into Notion research notes **you can follow by reading only the headings, figures, and captions**. Use it for paper walkthroughs, literature reviews, technical surveys, and recurring research series. Original paper figures sit right after the paragraph that introduces them, captions say where to look, and every number traces back to a specific table and cell in the source.

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-37352f?style=flat-square)](SKILL.md)
[![Version 1.2.0](https://img.shields.io/badge/version-1.2.0-d9730d?style=flat-square)](CITATION.cff)
[![No runtime dependencies](https://img.shields.io/badge/runtime_deps-none-2383e2?style=flat-square)](#good-to-know)
[![MIT license](https://img.shields.io/badge/License-MIT-4d7c0f?style=flat-square)](LICENSE)

**[Three examples](#examples)** · [Install](#install) · [Usage](#usage) · [FAQ](#faq) · [Skill guide](SKILL.md)

[简体中文](README.md) · **English**

</div>

## Why this exists

Ask an AI to organize papers and you usually get a list of summaries in paper order. Every entry carries the same Background / Method / Results / Conclusion labels, figures are piled at the end or missing, "improved by 64%" never says compared with what, and the authors' conclusions blend into the AI's own inferences. You learn what each paper says but not what question they answer together, and you cannot compare the numbers with anything.

This skill arranges the same material differently. Here is one paper (SWE-agent, NeurIPS 2024) written both ways:

<p align="center">
  <a href="examples/before-after/"><img src="examples/before-after/assets/before-after.png" width="860" alt="The same SWE-agent paper written two ways: left, background/method/results/conclusion with an uncaptioned figure at the end; right, a concrete scene, an orange judgment, the original figure with a caption, and numbers with denominators and baselines" /></a>
</p>

*Both sides are rendered locally in Notion's layout, not Notion screenshots. The left side is a typical summary written for contrast. The examples are in Chinese, the skill's main language; it writes in whatever language you ask for. [See what changed, line by line](examples/before-after/).*

<a name="examples"></a>

## Examples

Each example has the input prompt, the full output, and a list of what to look for. All paper figures come from CC BY 4.0 arXiv papers, cropped by caption with the repository's [crop script](scripts/crop_figure.py); every caption names the source, page, and license.

| 01 · Paper walkthrough (New) | 02 · Before and after (Revise) | 03 · Deepen in place (Deepen) |
| :---: | :---: | :---: |
| [<img src="examples/swe-agent-walkthrough/assets/preview.png" width="260" alt="SWE-agent walkthrough preview: opening scene, orange judgment, paper Figure 1 with an italic caption" />](examples/swe-agent-walkthrough/) | [<img src="examples/before-after/assets/before-after.png" width="260" alt="Before and after: a list-style summary on the left, a question-led page on the right" />](examples/before-after/) | [<img src="examples/deepen-in-place/assets/preview.png" width="260" alt="Deepen preview: a new 3.1 inserted at the start of section 3 explaining where SWE-bench's 2,294 tasks come from" />](examples/deepen-in-place/) |
| One paper, one page. A 3,093-line file carries the whole page, four original figures each answer one question, and a table maps four numbers from the abstract, introduction, and results back to cells in Table 1.<br>[Full page](examples/swe-agent-walkthrough/page.md) · [What to look for](examples/swe-agent-walkthrough/) | A Background / Method / Results summary rewritten to start from a scene, with denominators and baselines on every number, and the "future work is promising" line cut.<br>[Before](examples/before-after/before.md) · [After](examples/before-after/after.md) · [What changed](examples/before-after/) | "Make this page deeper": no separate "deep version" page. The skill lists the edits first, inserts a new subsection where it belongs, and updates the signpost, the scope table, the closing, and the references.<br>[Edit list and inserted section](examples/deepen-in-place/) |

A smaller example that needs no paper: [one paragraph that sets up a self-drawn schematic](examples/figure-led-section.md), about whether a warning should appear at step three or only in the final summary.

## Install

**Claude Code**

```bash
git clone https://github.com/yuzhang-zhong/yuzhang-style-notion.git ~/.claude/skills/yuzhang-style-notion
```

In Windows PowerShell, replace `~` with `$HOME`.

**Codex, Cursor, Gemini CLI, GitHub Copilot, and other clients:** install with the cross-client [skills](https://github.com/vercel-labs/skills) CLI (Node.js 22.20 or later). It asks which client to install into; by default it installs into the current project, and `-g` installs globally.

```bash
npx skills add yuzhang-zhong/yuzhang-style-notion
```

**Without installing:** hand [SKILL.md](SKILL.md) and the reference files you need to the assistant in the conversation.

## Usage

Once installed, just ask. A new page:

```text
Use yuzhang-style-notion to write a walkthrough note on the SWE-agent paper.
Use screenshots of the original figures, each right after the paragraph that discusses it;
every number should trace back to a cell in the paper's tables.
```

Several papers compared on one page:

```text
Use yuzhang-style-notion to write a survey page on evaluating coding agents. Research papers from
the past year, say first what they are all trying to solve, then group them by approach. End with
open problems, each backed by paper evidence.
```

Revise, deepen, or translate an existing page:

```text
Keep my structure, figures, and voice. Only fix the wording.
```

```text
Make this page deeper and add a few papers from the past year. Edit the original page.
```

```text
Translate it into English paragraph by paragraph. Don't summarize, and keep every figure and caption in place.
```

The skill first decides whether this is a new page, a revision, a deepening, or a translation, and changes only as much as that mode allows. [SKILL.md](SKILL.md) describes the four modes.

## How a page comes together

**Five opening blocks.** A concrete scene → one orange-highlighted judgment → a figure → how this page differs from its neighbors → a one-line bold flow. In the walkthrough example the scene is "a 3,093-line file that a shell dumps all at once", and the judgment is "the model didn't change; what it sees at each step did".

**Rhythm for each paper.** Pose the problem → show the figure → a caption that points → what the figure supports and what it doesn't. The opening scene comes back between sections, so several methods are compared on the same example.

**Number scope.** Denominator, budget, single run or best-of-N, which baseline, which version. When the abstract and a table disagree, the page says so and states which one it uses:

| Typical AI summary | With this skill |
| --- | --- |
| Listed paper by paper | Organized around the reader's questions; each section answers a different one |
| Same subheadings on every paper | What broke, what the authors changed, and how far the evidence goes |
| Figures at the end, or none | Each figure follows the paragraph that sets it up; the caption says where to look, the source, and the license |
| "12.5% resolved", "64% better" | "286 of 2,294 tasks, single run, $4 per task", "18.00% vs 11.00% on a 300-task subset" |
| Findings and inferences mixed | What the authors report kept apart from your own arithmetic, which is labeled |
| "Future work is promising" | One comparison you can run now: the single change, the metric, and what result would make you drop the idea |

Details: [page patterns](references/page-patterns.md) and [number scope](references/number-scope.md) (both in Chinese).

<a name="good-to-know"></a>

## Good to know

The skill has no runtime dependencies and never connects to or changes Notion by itself. To have the assistant write into Notion, connect a Notion connector in your client and grant it write access. Without one, the Markdown output works in Obsidian, Feishu Docs, Yuque, or a blog.

Paper figures are used directly only when the license allows it. If the arXiv abstract page shows CC BY, CC BY-SA, or CC0, crop with attribution. arXiv's default license does not grant reuse; then the page links to the figure or redraws a schematic from the method description and says so in the caption. The rules are distilled from the author's long-running research notes. This public version contains only general rules and examples built on public papers, with no private Notion pages.

<details>
<summary>What's in the repository: references, templates, and scripts</summary>

| File | Role |
| --- | --- |
| [SKILL.md](SKILL.md) | The workflow for the four modes (new, revise, deepen, translate); the entry point the assistant reads |
| [references/page-patterns.md](references/page-patterns.md) | Title formula, five-block opening, running example, paper rhythm, caption forms, tables, closing, series hub page |
| [references/visual-execution.md](references/visual-execution.md) | Choosing, capturing, cropping, and crediting figures; license and privacy checks |
| [references/number-scope.md](references/number-scope.md) | Denominators, budgets, best-of-N, scoring, self-built dev sets, versions, abstract-vs-table mismatches |
| [references/survey-research.md](references/survey-research.md) | Survey pages: topic choice, two research rounds, evidence log, grouping, evidence-backed ending |
| [references/notion-execution.md](references/notion-execution.md) | Notion block syntax, image uploads, in-place deepening, post-write checks, recurring series updates |
| [references/runbook.md](references/runbook.md) | Checks from input to delivery, plus a five-minute dry run that needs no Notion |
| [templates/research-note.md](templates/research-note.md) | Single-question note: from one question to a usable next step |
| [templates/topic-survey.md](templates/topic-survey.md) | Topic survey: several papers or approaches compared on one page |
| [scripts/crop_figure.py](scripts/crop_figure.py) | Crops one figure or table from a paper PDF by its caption (needs PyMuPDF); open every crop before using it |
| [scripts/check_discovery.py](scripts/check_discovery.py) | Checks that the terms in the [fixed search queries](tests/discovery_queries.json) appear in the README, SKILL.md, and llms.txt |
| [examples/](examples/) | The three examples above, plus a small self-drawn schematic example |

Crop a figure:

```bash
pip install pymupdf
python scripts/crop_figure.py paper.pdf "Figure 3" fig3.png
python scripts/crop_figure.py paper.pdf "Table 1" table1.png --caption-above
```

Check discoverability before a release:

```bash
python scripts/check_discovery.py
```

</details>

<a name="faq"></a>

## FAQ

### How is this different from asking ChatGPT or Claude to summarize papers?

A summary answers "what does each paper say". This skill first finds the question several papers answer together, orders the page by that question, and gives every figure a question to answer. Numbers carry their source, version, and scope, and the AI's own arithmetic is kept apart from the authors' conclusions. The [before-and-after example](examples/before-after/) lists the differences.

### Do I have to use Notion?

No. The rules are platform-neutral, and the Markdown output works in Obsidian, Feishu Docs, Yuque, or a blog. Orange and yellow highlights and toggles are native Notion blocks; on other platforms, swap in their highlight and collapse syntax.

### Which AI clients does it support?

Any client that reads `SKILL.md`, such as Claude Code, the Claude apps, Codex, Cursor, Gemini CLI, and GitHub Copilot. In a chat window without skill support, paste the contents of SKILL.md.

### Will it make up results or numbers?

The skill requires removing unsupported claims or marking them unverified, labeling the assistant's own arithmetic, labeling schematics as schematics, and never claiming a check it did not see rendered. A person should still verify key numbers against the source.

### Can I put paper figures directly into my notes?

Being publicly accessible is not permission to republish. The skill checks the license and attribution requirements of every figure: on arXiv, read the license on the abstract page; CC BY, CC BY-SA, and CC0 allow use with attribution, while arXiv's default license does not. When the license is unclear, link to the figure or draw a schematic from the method description and say in the caption that it is not the original. Screenshots are checked for names, IDs, and internal interfaces before upload.

### Can it make an existing note deeper?

Yes. Say "make this page deeper" and the skill inserts new subsections into the original page and updates every place that refers to them (the opening signpost, summary tables, references), instead of creating a separate "deep version". See the [deepen example](examples/deepen-in-place/).

### Can it write a new page on a schedule?

Yes, with your client's scheduled tasks. The last section of [Notion execution](references/notion-execution.md) lists what the task prompt must state: the parent page and topics already covered, model pages, research depth, language, stopping when Notion tools are missing, and the checks and report after writing.

### Can it write notes in English?

Yes. The skill writes in the language you ask for. Translations stay paragraph-for-paragraph and keep figure order, links, and number scope.

## License and citation

[MIT](LICENSE). Paper figures in the examples belong to their authors and are used with attribution under CC BY 4.0. To cite the skill, use "Cite this repository" on the GitHub page; it reads [CITATION.cff](CITATION.cff).

## Related projects

Other Agent Skills by [Yuzhang Zhong](https://github.com/yuzhang-zhong):

- [roblox-style-video](https://github.com/yuzhang-zhong/roblox-style-video): 9:16 Roblox-style blocky-avatar short-video Agent Skill with a local 3D previewer.
- [lego-style-video](https://github.com/yuzhang-zhong/lego-style-video): 9:16 LEGO-style brickfilm stop-motion short-video Agent Skill with a local 3D previewer.
- [minecraft-style-video](https://github.com/yuzhang-zhong/minecraft-style-video): 9:16 Minecraft voxel character, mob, and block short-video Agent Skill.
- [skill-onboarding](https://github.com/yuzhang-zhong/skill-onboarding): post-install read-only Agent Skill probe that builds a one-page cheat sheet of hidden commands and prompts.
- [API-Guard](https://github.com/yuzhang-zhong/API-Guard): zero-dependency OS keychain API key vault CLI and Skill that keeps `.env` secrets away from coding agents.
