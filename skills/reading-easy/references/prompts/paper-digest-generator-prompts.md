# paper-digest-generator Prompts

## 使用场景

用于从论文条目、搜索结果、Zotero collection 或用户粘贴的标题摘要生成 Markdown 中文论文速递。

## 适合输入

论文标题、链接、来源、日期、作者、摘要、关键词、Zotero metadata、CSV/BibTeX/RIS 摘要。

## 推荐 Prompt

```text
请使用 reading_easy 的 paper-digest-generator 模块，把下面论文条目整理成中文论文速递。

domain_expert_mode: general
output_language: Chinese
output_mode: file-first
output_root: reading_easy_outputs/research_digests/
chat_response: only return file path, file purpose, 3-5 bullet summary, and next action

筛选条件：
- field:
- keywords:
- date_range:
- source:
- number_of_papers:
- priority_rule: relevance_to_topic / novelty / method_value / dataset_value / review_value

请对每篇论文输出：
- 中文标题 / English Title
- Link
- Source
- Date
- Authors
- Field
- Keywords
- 中文摘要
- 一句话总结
- 为什么值得关注
- 适合谁读
- 阅读优先级：精读 / 速读 / 暂缓
- 推荐理由

请将完整输出写入 `.md` 文件，不要在聊天框中输出全文。最终聊天回复只包含：已生成文件路径、文件用途、3-5 条摘要、下一步建议。

只做速递，不做完整精读。若输入只有 title 和 abstract，不要编造全文内容。

论文条目：
```

## 输出格式

使用 `templates/paper-digest-generator-template.md`，默认写入 `reading_easy_outputs/research_digests/`。

## 注意事项

- 不绑定 arXiv、飞书或任何平台。
- 不声称已经完成 API 抓取，除非外部工具确实提供了数据。
- 除非用户明确要求 inline output，否则不要在聊天框粘贴完整 Markdown。

## 示例输入

```text
Source: PubMed manual export
Title: Wearable sensors for early detection of sleep disorders
Abstract: ...
```

## 示例输出片段

```markdown
### 阅读优先级
速读

### 推荐理由
适合作为背景材料了解可穿戴传感器在睡眠障碍筛查中的应用，但仅凭摘要无法判断样本规模和临床验证质量。
```
