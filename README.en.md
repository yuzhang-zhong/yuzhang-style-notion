[简体中文](README.md) · **English**

# yuzhang-style-notion

An Agent Skill that helps AI assistants such as Claude Code and Codex turn papers and research material into Notion research notes **you can follow by reading only the headings, figures, and captions**. Each page starts from one concrete question, original paper figures and real screenshots sit right after the paragraph that introduces them, and every number can be traced back to its source and version.

[Install](#install) · [Usage](#usage) · [Worked example](examples/figure-led-section.md) · [FAQ](#faq)

![Two timelines run the same four steps. The top one flags the wrong file at step three; the bottom one flags it only in the final summary.](assets/intervention-timing.svg)

*A schematic that ships with the skill, not a product screenshot or an experimental result. The note section it belongs to is in the [worked example](examples/figure-led-section.md) (Chinese).*

## What it fixes

Ask an AI to organize a set of papers and you usually get a list of summaries in paper order. Every entry has the same Background / Method / Results labels, figures are piled at the end or missing, numbers come without denominators, and the authors' conclusions blend into the AI's own inferences. You learn what each paper says but not what question they answer together.

This skill arranges the same material differently:

| Typical AI summary | With this skill |
| --- | --- |
| Listed paper by paper | Organized around the reader's questions; each section answers a different one |
| Same subheadings stamped on every paper | What broke, what the authors changed, and how far the evidence goes |
| Figures at the end, or none | Each figure follows the paragraph that sets it up, and its caption says where to look |
| "Accuracy improved by 13%" | Denominator, comparison group, and version included; percent and percentage points kept apart |
| Findings and inferences mixed | What the authors report is kept separate from your own judgment |

The rules are distilled from the author's own long-running research notes. This public version contains only general rules and self-made examples: no private Notion pages, screenshots, or internal research material.

## Install

**Claude Code**

```bash
git clone https://github.com/yuzhang-zhong/yuzhang-style-notion.git ~/.claude/skills/yuzhang-style-notion
```

In Windows PowerShell, replace `~` with `$HOME`.

**Codex, Cursor, Gemini CLI, and other clients**: install with the [skills](https://github.com/vercel-labs/skills) CLI (requires Node.js 22.20 or later). It asks which clients to install to; installs go into the current project by default, and `-g` installs globally.

```bash
npx skills add yuzhang-zhong/yuzhang-style-notion
```

**Without installing**: give [SKILL.md](SKILL.md) and the reference files you need to the assistant in the conversation.

The skill has no runtime dependencies (the optional PDF crop helper needs PyMuPDF) and does not connect to or modify Notion by itself. To have the assistant write straight into Notion, your client needs a Notion connector with write access.

## Usage

Write a new page:

> Use yuzhang-style-notion to organize these papers. First say what problem they share, then follow that problem through. Use original figures or real screenshots and put each one back in the paragraph it belongs to; the caption should tell me where to look. Keep the results separate from my own judgment.

Revise or translate an existing page:

> Keep my structure, figures, and voice. Only fix the wording.

> Translate this into Chinese paragraph by paragraph. Don't summarize, and keep every figure and caption where it is.

The skill first decides whether the job is a new page, a revision, a deepening of an existing page, or a translation, and that decides how much it changes. When deepening, it edits the original page in place instead of creating a parallel "deep version", and updates the signposts, summary tables, and references to match. [SKILL.md](SKILL.md) describes the four modes.

## What a page looks like

The opening has five blocks: a concrete scene → one orange-highlighted judgment → a figure → how this page differs from neighboring pages → one bold line mapping the whole page. After that, each section answers one question. Papers follow the order *set up a question → place the figure → caption → what it does and does not show*, and the opening example comes back between sections. The page ends with a contrast you could run next, and references with version notes go in a collapsed block.

The [worked example](examples/figure-led-section.md) walks one section through a fictional scenario. [Page patterns](references/page-patterns.md) lists the concrete conventions for titles, captions, tables, and closings.

## What's in the repo

Files other than SKILL.md, the figure guide, and the crop helper are written in Chinese.

- [SKILL.md](SKILL.md): the workflow for new pages, revisions, and translations. This is the file the assistant reads.
- [Page patterns](references/page-patterns.md): title formula, the five-block opening, the running example, paper paragraphs, two caption forms, three kinds of table, the closing, and the series hub page.
- [Visual execution](references/visual-execution.md): choosing, capturing, cropping, and crediting figures, plus rights and privacy checks.
- [Number scope](references/number-scope.md): denominators, budgets, single run vs best-of-N, scoring, authors' own dev sets, versions, and what to do when the abstract and the tables disagree.
- [Survey research](references/survey-research.md): choosing a topic, two research rounds, an evidence log, grouping routes, and an evidence-backed ending.
- [Notion execution](references/notion-execution.md): block syntax, image uploads, deepening a page in place, checking the page after writing, and prompts for recurring series updates.
- [Runbook](references/runbook.md): checks from input to delivery, with a five-minute dry run that needs no Notion access.
- [PDF figure crop helper](scripts/crop_figure.py) (optional, needs PyMuPDF): crops one figure by its caption; every crop still needs a look before use.
- [Single-question template](templates/research-note.md): from one question to a usable next step.
- [Topic survey template](templates/topic-survey.md): several papers or approaches compared on one page.
- [Worked example](examples/figure-led-section.md): one paragraph leads into a figure, then explains what the figure shows.

## FAQ

### How is this different from asking an AI to summarize papers?

A summary answers "what does each paper say". This skill first finds the question the papers answer together, orders the page by that question, and gives every figure a question to answer. Numbers carry their source, version, and scope, and the AI's own inferences stay separate from the authors' conclusions.

### Do I have to use Notion?

No. The method is platform-neutral, and the Markdown output works in Obsidian, Lark/Feishu Docs, Yuque, or a blog. Orange and yellow highlights and toggles are native Notion blocks; on another platform, use its own highlight and collapse syntax.

### Which AI clients does it support?

Any client that reads `SKILL.md`, such as Claude Code, the Claude apps, Codex, Cursor, and Gemini CLI. In a chat that doesn't support skills, paste the contents of SKILL.md.

### Will it make up results or numbers?

The skill says to delete facts it cannot source or mark them unverified, to label self-made schematics as illustrative, and never to claim a mobile layout check without seeing the rendered page. A person should still check the key numbers against the original.

### Can I put figures from papers straight into my notes?

Being publicly accessible is not the same as being free to republish. The skill checks each figure's license and credit requirements. For arXiv papers the license is on the abstract page: CC BY, CC BY-SA and CC0 allow reuse with credit, while arXiv's default license does not. When reuse is unclear, it links to the original or draws its own schematic from the method description and labels it as not the paper's figure. Screenshots are checked for names, IDs, and internal UI before upload.

### Can it write notes in English?

Yes. It writes in the language you ask for. Translations go paragraph by paragraph and keep figure order, links, and numeric scope.

## License and citation

[MIT](LICENSE). To cite it in an article or project, use "Cite this repository" on the repo page, which reads from [CITATION.cff](CITATION.cff).
