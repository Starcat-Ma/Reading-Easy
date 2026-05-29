# Quick Start

## Step 1: Choose A Module

| Goal | Module |
|---|---|
| 判断单篇论文是否值得读 | `paper-reading-decision` |
| 梳理一个研究主题 | `research-topic-mapper` |
| 做论文速递 | `paper-digest-generator` |
| 写周报 | `weekly-research-reporter` |
| 连接 Zotero 和 Obsidian | `zotero-obsidian-note-maker` |

## Step 2: Prepare Input

尽量提供：

- 标题、摘要、作者、年份、链接
- DOI 或 arXiv/PubMed/OpenAlex URL
- 论文全文片段或用户笔记
- 研究主题和关键词
- Zotero citekey 或 collection 名称

## Step 3: Copy Prompt

从 `prompts/` 中选择对应 prompt，替换输入内容。

## Step 4: Save Output

建议将输出保存到 Obsidian，并用 Zotero citekey 连接 PDF 和 citation metadata。

默认情况下，`reading_easy` 应直接生成 `.md` 文件。聊天框只返回文件路径、用途、3-5 条摘要和下一步建议。
