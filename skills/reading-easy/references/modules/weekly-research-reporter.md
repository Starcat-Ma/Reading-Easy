# Module: weekly-research-reporter

## 定位

`weekly-research-reporter` 将原 `weekly-lab-update` 泛化为适合所有科研用户的周报模块。它适合理论、计算、实验、观测、工程、医学、社会科学和交叉学科研究。

## Report A: Literature Reading Weekly Report

用于总结一周阅读的文献。

必须包括：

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

推荐结构：

```markdown
# Weekly Literature Reading Report

## 1. Reading Scope This Week

## 2. Papers Read
| Paper | Topic | Method | Data | Key Result | Reading Priority |
|---|---|---|---|---|---|

## 3. Method Summary

## 4. Innovations

## 5. Results and Findings

## 6. Connections Between Papers

## 7. Key Takeaways

## 8. Questions Remaining

## 9. Plan for Next Week
```

## Report B: Research Progress Weekly Report

用于总结一周科研工作进展。

必须包括：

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

推荐结构：

```markdown
# Weekly Research Progress Report

## 1. Goals This Week

## 2. Completed Work

## 3. Data / Experiment / Computation Progress

## 4. Analysis Results

## 5. Figures / Tables / Outputs

## 6. Problems Encountered

## 7. Problems Solved

## 8. Unresolved Issues

## 9. Decisions Made

## 10. Plan for Next Week

## 11. Questions for Supervisor / Collaborators
```

## Writing Rules

- 不要只生成流水账。
- 突出“这一周科研上真正推进了什么”。
- 如果用户提供的是零散记录，先自动归并成阅读、数据、分析、代码、问题、计划。
- 信息不足时保留 `Missing Information` 部分。
