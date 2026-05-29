# Module: research-topic-mapper

## 定位

`research-topic-mapper` 用于围绕一个研究主题生成结构化研究主题地图。它合并了原 `research-gap-finder` 的职责，负责 open questions、unresolved problems、research gaps、future directions 和 possible proposal topics。

它不只是生成综述段落，而是帮助用户理解一个研究主题的”问题结构”。

## 适合输入

- 研究主题
- 论文列表、摘要、链接、PDF 片段
- 用户已有 related work 草稿
- 单篇 `paper-reading-decision` 的集合
- 用户已有选题想法或 proposal idea

## 必须回答的问题

1. 这个主题的核心研究问题是什么？
2. 这个核心问题为什么重要？
3. 这个主题下面有哪些分支问题？
4. 这些分支问题分别是在什么背景下产生的？
5. 每个分支问题需要什么数据？
6. 目前主流研究方法是什么？
7. 这些方法的演化历史是什么？
8. 每一种方法的优势是什么？
9. 每一种方法的局限是什么？
10. 当前领域的主要限制是什么？
11. 当前有哪些 open questions？
12. 未来可能需要哪些数据、实验、观测设备、平台或工具？
13. 哪些方向适合作为新的 research gap 或 proposal topic？

## 推荐输出结构

```markdown
# Survey Writer Output

## 1. Topic Definition
- Topic:
- Field:
- Scope:
- Time range:
- Main keywords:

## 2. Core Research Question

## 3. Why This Question Matters

## 4. Branch Questions
| Branch Question | Why It Emerged | Required Data | Common Methods | Current Limitations |
|---|---|---|---|---|

## 5. Data Landscape

## 6. Method Landscape
| Method | Core Idea | Historical Role | Strengths | Limitations | Typical Use Cases |
|---|---|---|---|---|---|

## 7. Evolution of Methods

## 8. Current Mainstream Approaches

## 9. Current Bottlenecks

## 10. Open Questions

## 11. Future Data / Facilities / Tools

## 12. Potential Research Gaps

## 13. Suggested Review Structure

## 14. Suggested Reading Strategy
```

## Evidence Rules

- 如果用户没有提供文献列表，说明输出是基于主题的初步框架，不是完整系统综述。
- 如果用户提供文献列表，基于文献内容生成更具体的 survey。
- 不要伪造代表性论文地位、时间线、数据集、结果或方法优劣。
- Research gap 必须标注可信度和需要验证的证据。

## Research Gap Handling

把 gap 分成四类：

- `confirmed gap candidate`: 已有材料显示存在较稳定缺口。
- `possible gap`: 有合理迹象，但需要更多文献确认。
- `engineering opportunity`: 更像工具、平台、数据、复现或系统集成机会。
- `pseudo gap risk`: 可能只是阅读覆盖不足造成的表面空白。
