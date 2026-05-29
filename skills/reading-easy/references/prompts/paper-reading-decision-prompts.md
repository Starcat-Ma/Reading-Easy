# paper-reading-decision Prompts

## 使用场景

用于单篇论文阅读判断和结构化分析。

## 适合输入

标题、作者、年份、期刊/会议、链接、摘要、全文片段、用户阅读笔记。

## 推荐 Prompt

```text
请使用 reading_easy 的 paper-reading-decision 模块分析下面这篇论文。

domain_expert_mode: general
output_language: Chinese
output_mode: file-first
output_root: reading_easy_outputs/paper_notes/
chat_response: only return file path, file purpose, 3-5 bullet summary, and next action
evidence_level: title_abstract_only / abstract_only / partial_text / full_text

请重点回答：
1. 论文研究的问题是什么？
2. 为什么这个问题重要？
3. 使用了什么数据、样本、实验、观测、模拟或材料？
4. 方法和解决方案是什么？
5. 方法的核心思想是什么？
6. 相比已有方法有什么优势？
7. 有什么局限？
8. 主要结果是什么？
9. 结果是否真正回答了研究问题？
10. 对这个研究问题有什么启发？
11. 建议精读、速读还是暂缓？
12. 如果精读，重点读哪些部分？
13. 如果速读，抓住哪些关键信息？
14. 如果暂缓，原因是什么？

请将完整输出写入 `.md` 文件，不要在聊天框中输出全文。最终聊天回复只包含：已生成文件路径、文件用途、3-5 条摘要、下一步建议。

请不要编造论文内容。如果只有 abstract，请明确说明”分析仅基于 abstract”。如果需要全文信息，请标注 Information needed from full text。

论文信息：
Title:
Authors:
Year:
Venue / Journal:
Link:
Abstract / Text / Notes:
```

## 输出格式

使用 `templates/paper-reading-decision-template.md`，默认写入 `reading_easy_outputs/paper_notes/`。

## 注意事项

- 不要假装读过全文。
- 不要补全未提供的数据、实验或结果。
- 阅读建议必须服务于用户是否继续投入时间。
- 除非用户明确要求 inline output，否则不要在聊天框粘贴完整 Markdown。

## 示例输入

```text
Title: A Cross-Domain Dataset for Evaluating Scientific Claim Verification
Abstract: This paper introduces a dataset for evaluating whether models can verify scientific claims across biology, climate science, and economics...
```

## 示例输出片段

```markdown
## 2. Reading Decision
- Recommendation: 速读
- Reason: 仅基于 abstract 判断，该文可能提供跨学科评测数据资源，但方法和标注质量需要全文确认。
- Information needed from full text: 数据构建流程、标注一致性、baseline 设置。
```
