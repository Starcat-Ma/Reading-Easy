# Module: zotero-obsidian-note-maker

## 定位

`zotero-obsidian-note-maker` 用于连接 Zotero、Obsidian 和未来的文献爬取工具。它先定义通用知识管理接口、文件结构和 Markdown 规范，不要求立即实现真实 API 调用。

## Goal Workflow

```text
Paper Source / API / Manual Input
        -> Paper Digest Generator
        -> Paper Reading Decision
        -> Research Topic Mapper
        -> Weekly Research Reporter
        -> Obsidian Knowledge Base
        -> Zotero Citation / Metadata Management
```

## Zotero Metadata Fields

- `citekey`
- `title`
- `authors`
- `year`
- `DOI`
- `URL`
- `abstract`
- `tags`
- `collection`
- `PDF path`
- `notes path`
- `related papers`

Supported export or manual input formats:

- BibTeX
- Better BibTeX citekey
- RIS
- CSV
- Zotero RDF
- manually copied metadata

## Obsidian Note Fields

- YAML frontmatter
- tags
- aliases
- citekey
- paper status
- reading status
- research topic
- related notes
- backlinks
- note type
- created date
- updated date

## Obsidian Paper Note Example

```markdown
---
type: paper-note
title:
citekey:
authors:
year:
doi:
url:
tags:
  - paper
  - literature
field:
topic:
reading_status: unread / skimmed / deep-read
priority: high / medium / low
created:
updated:
---

# Title

## Summary

## Research Question

## Method

## Results

## Limitations

## My Notes

## Related Notes
```

## Future Adapter Design

Future literature tools should convert platform-specific metadata into one common schema:

```yaml
paper_id:
source:
title:
authors:
year:
date:
abstract:
url:
doi:
categories:
keywords:
pdf_url:
citation_count:
zotero_citekey:
local_pdf_path:
note_path:
```

This schema can feed `paper-digest-generator`, `paper-reading-decision`, Obsidian notes, and Zotero metadata alignment.
