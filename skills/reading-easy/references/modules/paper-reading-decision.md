# Module: paper-reading-decision

## 定位

`paper-reading-decision` 用于单篇论文的阅读决策与结构化分析。典型场景是研究生或科研人员拿到一篇新论文后，希望快速判断这篇论文是否值得精读、速读或暂缓。

## 适合输入

- 标题、作者、年份、期刊或会议、链接
- abstract
- 用户摘录的 introduction、method、results、discussion
- PDF 内容或用户阅读笔记

## 必须回答的问题

1. 这篇论文研究的问题是什么？
2. 这个问题为什么重要？
3. 论文使用了什么数据、样本、实验、观测、模拟或材料？
4. 论文的解决方法是什么？
5. 该方法的核心思想是什么？
6. 该方法相比已有方法有什么优势？
7. 该方法有什么局限性？
8. 论文得到了什么主要结果？
9. 这些结果是否真正回答了研究问题？
10. 这篇论文对该问题有什么启发？
11. 这篇论文适合精读、速读还是暂缓？
12. 如果精读，应该重点读哪些部分？
13. 如果速读，应该抓住哪些关键信息？
14. 如果暂缓，原因是什么？

## 推荐输出结构

```markdown
# Paper Deep Note

## 1. Basic Information
- Title:
- Authors:
- Year:
- Venue / Journal:
- Link:
- Field:
- Keywords:

## 2. Reading Decision
- Recommendation: 精读 / 速读 / 暂缓
- Reason:
- Priority:
- Estimated reading time:

## 3. Research Problem

## 4. Data / Materials / Sample

## 5. Method and Solution

## 6. Method Advantages

## 7. Method Limitations

## 8. Main Results

## 9. Contribution

## 10. Inspiration for This Research Problem

## 11. Questions for Further Reading

## 12. Possible Connections to Other Papers
```

## Evidence Rules

- 不要编造论文内容。
- 如果用户只提供 abstract，必须说明分析基于 abstract。
- 如果需要全文才能判断，写入 `Information needed from full text`。
- 不要把论文 claim 当成已经被外部验证的事实。

## Reading Decision Heuristics

- `精读`：研究问题直接相关；方法、数据或结果对用户课题有明显启发；需要写入综述或复现。
- `速读`：主题相关但不是主线；主要用于补背景、看方法框架或理解数据来源。
- `暂缓`：相关性弱、证据不足、目前无法支撑投入时间，或用户当前目标不需要。
