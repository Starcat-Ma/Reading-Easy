# zotero-obsidian-note-maker Prompts

## 使用场景

用于把 Zotero metadata、BibTeX、手动论文信息或已有笔记转换为 Obsidian 友好的 Markdown 笔记。

## 适合输入

BibTeX、RIS、CSV、Zotero RDF、Better BibTeX citekey、论文元数据、PDF 路径、Obsidian note path、已有阅读笔记。

## 推荐 Prompt

```text
请使用 reading_easy 的 zotero-obsidian-note-maker 模块，把下面论文元数据和笔记转换为 Obsidian paper note。

output_language: Chinese
note_type: paper-note
output_mode: file-first
output_root: reading_easy_outputs/zotero_obsidian_notes/
chat_response: only return file path, file purpose, 3-5 bullet summary, and next action

请生成：
1. YAML frontmatter
2. Summary
3. Research Question
4. Method
5. Results
6. Limitations
7. My Notes
8. Related Notes

请保留 Zotero 相关字段：
- citekey
- title
- authors
- year
- doi
- url
- tags
- collection
- local_pdf_path
- note_path
- related papers

请将完整输出写入 `.md` 文件，不要在聊天框中输出全文。最终聊天回复只包含：已生成文件路径、文件用途、3-5 条摘要、下一步建议。

如果字段缺失，请留空或写 unknown，不要编造。

输入：
```

## 输出格式

使用 `templates/obsidian-paper-note-template.md`，默认写入 `reading_easy_outputs/zotero_obsidian_notes/`。

## 注意事项

- YAML 应保持可解析。
- tags 使用列表。
- citekey 优先使用 Better BibTeX citekey。
- 除非用户明确要求 inline output，否则不要在聊天框粘贴完整 Markdown。

## 示例输入

```text
citekey: wang2025scientificclaims
title: Cross-Domain Scientific Claim Verification
authors: Wang, A.; Lee, B.
year: 2025
doi:
url:
abstract:
```

## 示例输出片段

```markdown
---
type: paper-note
title: Cross-Domain Scientific Claim Verification
citekey: wang2025scientificclaims
reading_status: skimmed
priority: medium
---
```
