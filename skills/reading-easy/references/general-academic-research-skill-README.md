# General Academic Research Skill

一个面向科研用户的通用 AI Skill，用于支持论文深度阅读判断、主题综述写作、研究空白识别、文献速递生成、科研周报整理，以及 Zotero-Obsidian 知识管理衔接。

## Why This Skill?

科研工作里最耗时间的部分，往往不是“让 AI 写一段话”，而是判断材料值不值得读、问题结构是否清楚、文献之间如何连接、哪些结论有证据、哪些 gap 只是阅读不足造成的错觉。

General Academic Research Skill 的目标是帮助用户更快完成这些中间层工作：

- 判断一篇论文适合精读、速读还是暂缓。
- 理解一个研究主题的核心问题和分支问题。
- 梳理方法演化、数据需求、主流方法、局限性和 open questions。
- 生成 Markdown 中文科研速递。
- 整理每周文献阅读与科研进展。
- 将论文、笔记、综述和周报接入 Zotero 与 Obsidian。

它不替代研究者的判断，不承诺自动完成科研，也不伪造论文内容。

## Who Is It For?

- 本科高年级学生
- 硕士研究生
- 博士研究生
- 早期科研人员
- 跨学科进入新领域的研究者
- 需要 AI 辅助文献阅读、主题综述和科研知识管理的用户

适用学科包括但不限于自然科学、工程学、医学与生命科学、社会科学、数据科学和交叉学科研究。

## Core Modules

| Module | Purpose | Typical Output |
|---|---|---|
| `paper-reading-decision` | 单篇论文阅读决策与结构化分析 | Paper Reading Decision |
| `research-topic-mapper` | 研究主题地图、问题结构、方法演化、research gaps | Research Topic Mapper Output |
| `paper-digest-generator` | 从论文条目生成 Markdown 中文论文速递 | Paper Digest |
| `weekly-research-reporter` | 文献阅读周报与科研进展周报 | Weekly Reports |
| `zotero-obsidian-note-maker` | Zotero-Obsidian 元数据、笔记模板与集成接口 | Obsidian/Zotero schema |

`research-gap-finder` 已合并进 `research-topic-mapper`。`review-rebuttal`、`experiment-log-summarizer`、`benchmark-extractor` 不再是核心模块。

## Quick Start

1. 选择模块：
   - 单篇论文 -> `paper-reading-decision`
   - 一个主题或多篇文献 -> `research-topic-mapper`
   - 一组论文条目 -> `paper-digest-generator`
   - 一周阅读或进展记录 -> `weekly-research-reporter`
   - Zotero/Obsidian 知识库整理 -> `zotero-obsidian-note-maker`
2. 准备输入：
   - 最好提供标题、摘要、链接、DOI、作者、年份、全文片段或用户笔记。
   - 如果只有 abstract，输出会明确标注“仅基于 abstract”。
3. 复制 `prompts/` 中对应模块的 prompt，替换输入内容。
4. 将结果保存到 Obsidian，或与 Zotero citekey / PDF path / collection 对齐。

## Example Workflows

### New Paper Triage

```text
paper title + abstract
  -> paper-reading-decision
  -> reading decision: 精读 / 速读 / 暂缓
  -> Obsidian paper note
```

### Topic Survey

```text
research topic + paper list
  -> research-topic-mapper
  -> core question + branch questions + method landscape
  -> open questions + potential research gaps
```

### Weekly Research Loop

```text
papers read + progress notes + blockers
  -> weekly-research-reporter
  -> literature reading report
  -> progress report
  -> questions for supervisor / collaborators
```

## Zotero + Obsidian Workflow

Recommended workflow:

```text
Paper Source / API / Manual Input
        -> Paper Digest Generator
        -> Paper Reading Decision
        -> Research Topic Mapper
        -> Weekly Research Reporter
        -> Obsidian Knowledge Base
        -> Zotero Citation / Metadata Management
```

Zotero fields:

- `citekey`, `title`, `authors`, `year`, `DOI`, `URL`, `abstract`
- `tags`, `collection`, `PDF path`, `notes path`, `related papers`

Obsidian fields:

- YAML frontmatter, `tags`, `aliases`, `citekey`, `paper status`
- `reading_status`, `priority`, `research topic`, `related notes`, `backlinks`

See [docs/zotero_obsidian_workflow.md](docs/zotero_obsidian_workflow.md) and [docs/integration_design.md](docs/integration_design.md).

## Folder Structure

```text
general-academic-research-skill/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── docs/
├── modules/
├── prompts/
├── templates/
├── examples/
├── deprecated/
└── migration_report.md
```

## Examples

See:

- [examples/paper-reading-decision-example.md](examples/paper-reading-decision-example.md)
- [examples/research-topic-mapper-example.md](examples/research-topic-mapper-example.md)
- [examples/paper-digest-generator-example.md](examples/paper-digest-generator-example.md)
- [examples/weekly-literature-report-example.md](examples/weekly-literature-report-example.md)
- [examples/weekly-progress-report-example.md](examples/weekly-progress-report-example.md)
- [examples/obsidian-note-example.md](examples/obsidian-note-example.md)

## What This Skill Can Do

- Produce structured Markdown notes from provided research materials.
- Help judge reading priority for a paper.
- Organize topic surveys around problem structure instead of paper-by-paper summaries.
- Merge open questions and research-gap analysis into survey writing.
- Create digest-style Chinese paper updates from supplied paper metadata.
- Convert fragmented weekly records into readable research reports.
- Define Zotero and Obsidian metadata conventions.

## What This Skill Cannot Do

- It cannot read papers you did not provide.
- It cannot guarantee that a topic survey is systematic unless a sufficient search strategy and literature list are provided.
- It cannot fabricate citations, results, methods, datasets, experiments, or claims.
- It does not currently implement live crawlers or API connectors for arXiv, PubMed, OpenAlex, Crossref, Semantic Scholar, Google Scholar, Zotero, or Obsidian.
- It does not replace advisor feedback, peer review, statistical validation, domain expertise, or responsible research practice.

## Roadmap

The items below are future work, not current implemented capabilities.

- Add optional machine-readable JSON schemas for all core outputs.
- Add adapter examples for arXiv, PubMed, OpenAlex, Semantic Scholar, Crossref, and Zotero exports.
- Add validation scripts for template completeness and frontmatter consistency.
- Add more discipline-specific examples for medicine, engineering, social science, astronomy, economics, and biology.

## Contributing

Contributions are welcome when they preserve the core principles:

- Do not overclaim AI capability.
- Do not fabricate academic evidence.
- Keep outputs structured, reusable, and evidence-aware.
- Keep modules discipline-general unless a domain-specific extension is clearly labeled.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).
