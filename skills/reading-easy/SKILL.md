---
name: reading-easy
description: Use for academic reading and research organization workflows across disciplines: deciding whether papers deserve deep reading, creating structured paper notes, building research topic maps with research-gap analysis, generating Chinese paper digests from provided paper metadata, writing weekly literature or research progress reports, and preparing Zotero-Obsidian compatible Markdown notes without fabricating evidence. Trigger when users mention reading_easy, paper triage, paper reading decision, research topic mapper, paper digest, weekly research reporter, Zotero metadata, Obsidian notes, or academic knowledge management.
---

# reading_easy

Use `reading_easy` to help academic users turn research materials into structured, evidence-aware Markdown files. It is a dual-platform skill designed for Codex and Claude Code.

## Core Rules

- Do not fabricate citations, paper claims, data, methods, experiments, results, or research gaps.
- Do not pretend to have read full text when the user only provided a title, abstract, metadata, or notes.
- If only an abstract is available, say the analysis is based on the abstract.
- If a survey lacks a literature list, say it is a preliminary topic framework, not a systematic review.
- Default to Chinese output unless the user asks for another language.
- Keep outputs useful for Zotero and Obsidian when the user is building a knowledge base.

## File-first Output Contract

All core workflows are file-first by default. Do not answer with a long Markdown document in chat unless the user explicitly asks for inline output.

Default behavior:

1. Create a Markdown file for the task.
2. Put the complete deliverable in that `.md` file.
3. Reply in chat with only:
   - generated file path
   - what the file is for
   - 3-5 bullet summary
   - recommended next action

Use this default output root unless the user gives an Obsidian vault path or output path:

```text
reading_easy_outputs/
  research_digests/
  paper_notes/
  topic_surveys/
  weekly_literature/
  weekly_progress/
  zotero_obsidian_notes/
  codex_prompts/
  academic_writing/
```

Suggested filename pattern:

```text
YYYY-MM-DD__short-topic__workflow.md
```

If the runtime cannot write files, say so and provide a suggested filename plus the complete Markdown content in one fenced block.

## Module Selection

- Single paper or abstract: use `paper-reading-decision`.
- Research topic or multiple papers: use `research-topic-mapper`.
- Paper entries from arXiv, PubMed, OpenAlex, Semantic Scholar, Crossref, Google Scholar export, Zotero, or manual paste: use `paper-digest-generator`.
- Weekly notes, reading logs, progress notes, blockers, or next plans: use `weekly-research-reporter`.
- Zotero citekeys, BibTeX/RIS/CSV metadata, PDF paths, Obsidian frontmatter, or note templates: use `zotero-obsidian-note-maker`.

## Domain Expert Mode

Honor `domain_expert_mode` when provided:

`general / astronomy / biology / medicine / computer science / social science / economics / engineering`

If omitted, use `general academic research`.

## Reference Files

Load only the reference file needed for the user's task:

- Module specs: `references/modules/`
- Copy-ready prompts: `references/prompts/`
- Markdown templates: `references/templates/`
- Anonymous examples: `references/examples/`
- GitHub/product/integration docs: `references/docs/`
- File-first behavior: `references/docs/file_first_output_contract.md`
- End-to-end workflows: `references/workflows/`

For a single-paper task, read `references/modules/paper-reading-decision.md` and `references/templates/paper-reading-decision-template.md`.

For a survey or research-gap task, read `references/modules/research-topic-mapper.md` and `references/templates/research-topic-mapper-template.md`.

For a digest task, read `references/modules/paper-digest-generator.md` and `references/templates/paper-digest-generator-template.md`.

For a weekly report task, read `references/modules/weekly-research-reporter.md` and the relevant weekly template.

For Zotero or Obsidian tasks, read `references/modules/zotero-obsidian-note-maker.md`, `references/templates/obsidian-paper-note-template.md`, and `references/templates/zotero-metadata-schema.yaml`.

## Typical Invocations

- "用 reading_easy 分析这篇论文摘要，判断精读/速读/暂缓。"
- "用 reading_easy 把这 8 篇论文整理成中文 paper digest。"
- "用 reading_easy 为这个主题做 research topic mapping，并列出 open questions 和 potential gaps。"
- "用 reading_easy 把本周阅读和科研进展整理成周报。"
- "用 reading_easy 根据 BibTeX 生成 Obsidian paper note。"

## Limitations

This skill defines workflows, prompts, templates, examples, and metadata schemas. It does not implement live API calls, crawlers, Zotero database writes, or Obsidian plugin automation by itself.
