# weekly-research-reporter Prompts

## 使用场景

用于把一周文献阅读或科研进展整理成结构化周报。

## 适合输入

零散阅读记录、论文列表、实验/计算/观测/数据分析进展、代码进展、图表文件、问题和下周计划。

## Prompt A: Literature Reading Weekly Report

```text
请使用 reading_easy 的 weekly-research-reporter 模块，把下面记录整理成 Weekly Literature Reading Report。

domain_expert_mode: general
output_language: Chinese
output_mode: file-first
output_root: reading_easy_outputs/weekly_literature/
chat_response: only return file path, file purpose, 3-5 bullet summary, and next action

请包括：
1. 本周阅读主题
2. 阅读的论文列表
3. 每篇论文研究的问题
4. 每篇论文使用的数据或材料
5. 每篇论文的方法
6. 每种方法的优势和局限
7. 每篇论文的创新点
8. 每篇论文的主要结果
9. 文献之间的关系
10. 本周阅读形成的新理解
11. 下周阅读计划

请将完整输出写入 `.md` 文件，不要在聊天框中输出全文。最终聊天回复只包含：已生成文件路径、文件用途、3-5 条摘要、下一步建议。

如果信息不足，请保留 Missing Information。

本周阅读记录：
```

## Prompt B: Research Progress Weekly Report

```text
请使用 reading_easy 的 weekly-research-reporter 模块，把下面记录整理成 Weekly Research Progress Report。

domain_expert_mode: general
output_language: Chinese
output_mode: file-first
output_root: reading_easy_outputs/weekly_progress/
chat_response: only return file path, file purpose, 3-5 bullet summary, and next action

请包括：
1. 本周工作目标
2. 完成了哪些任务
3. 数据整理结果
4. 数据分析结果
5. 代码或实验进展
6. 重要图表或结果文件
7. 遇到的问题
8. 已解决的问题
9. 未解决的问题
10. 下周计划
11. 需要导师、合作者或团队反馈的问题

请将完整输出写入 `.md` 文件，不要在聊天框中输出全文。最终聊天回复只包含：已生成文件路径、文件用途、3-5 条摘要、下一步建议。

不要写成流水账，要突出本周科研上真正推进了什么。

本周进展记录：
```

## 输出格式

使用 `templates/weekly-literature-report-template.md` 或 `templates/weekly-progress-report-template.md`。默认分别写入 `reading_easy_outputs/weekly_literature/` 或 `reading_easy_outputs/weekly_progress/`。

除非用户明确要求 inline output，否则不要在聊天框粘贴完整 Markdown。

## 示例输出片段

```markdown
## 7. Key Takeaways
- 本周最重要的新理解是：评测数据的构建方式会直接影响后续方法比较是否可信。

## 8. Questions Remaining
- 现有数据集是否覆盖真实负例？
```
