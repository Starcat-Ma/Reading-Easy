# 小红书宣传规划

## 一句话卖点

一个帮研究生把论文阅读、综述框架、文献速递、科研周报和 Zotero-Obsidian 知识库串起来的通用 Academic Research Skill。

## 适合标题

- 研究生文献阅读终于不用散成一地了
- 我把论文精读、综述和周报做成了一个 AI Skill
- Zotero + Obsidian 用户可以试试这个科研工作流
- 不是代写论文，是帮你把科研材料整理清楚
- 文献读了很多但写不出综述？先拆问题结构

## 目标用户画像

- 刚开始读英文论文的高年级本科生
- 正在开题或写 related work 的硕士生
- 需要梳理大方向和 gap 的博士生
- 刚换方向的科研新人
- Zotero + Obsidian 知识管理用户

## 痛点描述

- 论文读完只剩零散摘抄。
- 不知道一篇论文该精读还是速读。
- 写综述时容易变成逐篇摘要堆叠。
- 每周科研进展很多但周报写不清。
- Zotero 管 citation，Obsidian 管笔记，两边很难连起来。

## 功能亮点

- 单篇论文：判断精读 / 速读 / 暂缓。
- 主题综述：拆核心问题、分支问题、方法演化和 open questions。
- 文献速递：把论文条目整理成中文 Markdown digest。
- 科研周报：区分文献阅读周报和科研进展周报。
- 知识管理：设计 Zotero citekey 和 Obsidian frontmatter。

## 使用前后对比

使用前：

- 文献笔记格式不统一。
- 综述没有问题结构。
- 周报像流水账。

使用后：

- 每篇论文都有可复用结构。
- 主题按核心问题、方法、数据和 gap 展开。
- 周报突出本周真正推进了什么。

## 示例使用场景

- 输入一篇论文摘要，输出 Paper Deep Note。
- 输入一个研究主题，输出 Survey Writer Output。
- 输入 10 篇论文条目，输出中文 Research Digest。
- 输入本周零散记录，输出 Weekly Research Progress Report。
- 输入 BibTeX，输出 Obsidian paper note。

## 配图建议

- 工作流图：Digest -> Deep Note -> Survey -> Weekly -> Obsidian/Zotero。
- Paper Deep Note 模板截图。
- Survey Writer 表格截图。
- Obsidian YAML frontmatter 截图。
- 使用前后笔记对比图。

## 笔记草稿 1

标题：研究生文献阅读，不要只让 AI 总结摘要

正文：

我做了一个 General Academic Research Skill，重点不是“让 AI 代写论文”，而是帮你判断一篇论文到底值不值得继续读。它会问：研究问题是什么？为什么重要？数据和方法是什么？结果有没有真的回答问题？最后给出精读、速读或暂缓建议。

适合刚开始大量读文献、容易被论文海淹没的同学。输出是 Markdown，可以直接放进 Obsidian。

## 笔记草稿 2

标题：写综述前，先把研究主题的问题结构拆出来

正文：

很多 related work 写不顺，是因为直接按论文一篇篇堆摘要。这个 skill 的 `research-topic-mapper` 会先拆核心问题、分支问题、数据需求、方法演化、主流方法、局限和 open questions。

它也会把 research gap 当作“待验证假设”，不会强行编创新点。适合开题、组会调研、proposal 前期准备。

## 笔记草稿 3

标题：Zotero + Obsidian 科研笔记可以这样串起来

正文：

我给这个 skill 设计了 `zotero-obsidian-note-maker`：Zotero 负责 citekey、PDF、DOI、collection；Obsidian 负责 paper note、topic note、weekly report 和 backlinks。

推荐路径是：论文来源 -> 文献速递 -> 单篇精读 -> 主题综述 -> 周报 -> Obsidian 知识库 -> Zotero 元数据管理。

## 避免夸大宣传

- 不说“自动完成科研”。
- 不说“自动代写论文”。
- 不说“保证找到创新点”。
- 不说“已经接入所有 API”。
- 强调辅助阅读、辅助整理、辅助思考。
