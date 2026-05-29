# research-topic-mapper Prompts

## 使用场景

用于围绕一个研究主题生成结构化研究主题地图，并识别 open questions、research gaps 和 proposal topic。

## 适合输入

研究主题、关键词、时间范围、论文列表、摘要、精读笔记、已有 related work。

## 推荐 Prompt

```text
请使用 reading_easy 的 research-topic-mapper 模块，为下面研究主题生成结构化研究主题地图。

domain_expert_mode: general
output_language: Chinese
output_mode: file-first
output_root: reading_easy_outputs/topic_surveys/
chat_response: only return file path, file purpose, 3-5 bullet summary, and next action
topic:
field:
scope:
time_range:
main_keywords:
literature_coverage: no_literature_list / partial_literature_list / curated_literature_list

请输出：
1. Topic Definition
2. Core Research Question
3. Why This Question Matters
4. Branch Questions 表格
5. Data Landscape
6. Method Landscape 表格
7. Evolution of Methods
8. Current Mainstream Approaches
9. Current Bottlenecks
10. Open Questions
11. Future Data / Facilities / Tools
12. Potential Research Gaps
13. Suggested Review Structure
14. Suggested Reading Strategy

请将 research-gap-finder 的职责合并进 research-topic-mapper：open questions、unresolved problems、research gaps、future directions、possible proposal topics 都在本输出中处理。

请将完整输出写入 `.md` 文件，不要在聊天框中输出全文。最终聊天回复只包含：已生成文件路径、文件用途、3-5 条摘要、下一步建议。

如果没有提供文献列表，请明确说明这是初步主题框架，不是完整系统综述。不要编造代表性论文、数据结果或时间线。

输入材料：
```

## 输出格式

使用 `templates/research-topic-mapper-template.md`，默认写入 `reading_easy_outputs/topic_surveys/`。

## 注意事项

- 主题地图要围绕问题结构，而不是逐篇摘要堆叠。
- Research gap 要写可信度和验证方式。
- 除非用户明确要求 inline output，否则不要在聊天框粘贴完整 Markdown。

## 示例输入

```text
Topic: Scientific claim verification across disciplines
Field: data science / interdisciplinary research
Literature list: none
```

## 示例输出片段

```markdown
## 10. Open Questions
- 不同学科的证据标准如何统一建模？
- 模型是否能区分“缺乏证据”和“证据相反”？

## 12. Potential Research Gaps
| Gap | Why It May Matter | Evidence Needed | Risk |
|---|---|---|---|
| 跨学科证据类型建模 | 不同领域证据形态差异大 | 需要系统文献和数据集对比 | 可能已有领域特定研究覆盖 |
```
