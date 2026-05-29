# Integration Design

## Current Status

当前 skill 只定义工作流、Markdown 格式和 metadata schema，不强制实现真实爬虫、API、Zotero 写入或 Obsidian 插件。

## Future Data Sources

未来可以通过 API 或爬虫接入：

- arXiv API
- OpenAlex API
- PubMed API
- Semantic Scholar API
- Crossref API
- Zotero export
- 自定义爬虫或人工导入

## Adapter Pattern

每个数据源应通过 `source_adapter` 接入：

```text
platform result
  -> source_adapter
  -> common metadata schema
  -> paper-digest-generator / paper-reading-decision / Obsidian / Zotero
```

## Common Metadata Schema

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

## Output Destinations

The same schema can feed:

- `paper-digest-generator`
- `paper-reading-decision`
- `research-topic-mapper`
- Obsidian paper notes
- Zotero metadata alignment

## Important Limitation

不要在文档或宣传中声称本项目已经实现上述 API。当前版本是接口设计和模板系统。
