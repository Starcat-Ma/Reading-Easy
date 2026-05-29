# 小红书帖子：reading_easy 文献阅读整理 Codex Skill

## 推荐标题

文献读完总是散？我做了一个 reading_easy 科研阅读 Skill

## 封面文案

```text
reading_easy
给研究生的文献阅读整理 Skill
论文精读 / 综述框架 / 科研周报 / Zotero + Obsidian
```

建议配图：`assets/promo/01-workflow.png`

## 正文

最近整理了一个适合 Codex 和 Claude Code 调用的科研阅读 Skill，叫 `reading_easy`。

它不是用来代写论文的，也不是自动完成科研的工具。更准确地说，它是一个“文献阅读整理工作流”：帮你把论文摘要、文献列表、阅读笔记、周报记录和 Zotero/Obsidian 信息整理成结构化 Markdown 文件。

适合这些场景：

- 刚拿到一篇论文，不知道要精读、速读还是先放一放。
- 读了很多篇文献，但 related work 还是一团散。
- 每周读了论文、做了分析，却写不清周报。
- Zotero 管 citation，Obsidian 管笔记，但中间很难接起来。

## 它能做什么

### 1. 单篇论文阅读判断

输入标题和摘要后，它会默认生成一个 `.md` 文件，整理：

- 研究问题是什么
- 为什么重要
- 数据/样本/材料是什么
- 方法核心思想是什么
- 优势和局限是什么
- 适合精读、速读还是暂缓

配图：`assets/promo/02-paper-reading-decision.png`

### 2. 主题综述框架

它不会只按“论文 A 说了什么、论文 B 说了什么”堆摘要，而是优先拆：

- 核心研究问题
- 分支问题
- 数据需求
- 方法演化
- 当前瓶颈
- open questions
- potential research gaps

配图：`assets/promo/03-research-topic-mapper.png`

### 3. Zotero + Obsidian 知识管理

它会保留 citekey、DOI、URL、PDF path、tags、reading status、related notes 等字段，方便你把论文笔记放进 Obsidian。

配图：`assets/promo/04-obsidian-note.png`

## 适合谁

- 高年级本科生
- 硕士研究生
- 博士研究生
- 刚进新方向的科研新人
- 用 Zotero + Obsidian 做知识管理的人

## 一句提醒

这个 Skill 的重点是辅助阅读、辅助整理、辅助思考。它不会替你判断研究价值，也不会替你完成真正的科研验证。重要结论还是要回到原论文、数据和导师/合作者讨论里确认。

## 标签建议

```text
#研究生日常
#文献阅读
#科研工具
#Codex
#ClaudeCode
#Zotero
#Obsidian
#论文阅读
#科研效率
#AI工具
```

## 评论区引导

```text
如果你也有“论文读了但笔记散、周报难写、综述没结构”的问题，可以试试把文献整理成统一模板。后面我也可以继续分享怎么把它上传到 GitHub 和怎么在 Codex/Claude Code 里调用。
```
