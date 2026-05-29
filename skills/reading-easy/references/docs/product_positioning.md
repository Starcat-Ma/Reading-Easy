# Product Positioning

## 一句话定位

General Academic Research Skill 是一个面向科研用户的通用 AI Skill，用于支持论文深度阅读判断、主题综述写作、研究空白识别、文献速递生成、科研周报整理，以及 Zotero-Obsidian 知识管理衔接。

## 核心价值

它帮助用户把论文、主题、周报和知识库连接起来，减少碎片化阅读和重复整理。

它不替代科研判断，而是辅助用户更快完成：

- 判断论文是否值得继续读。
- 从主题中拆出核心问题和分支问题。
- 识别方法演化、数据需求、局限和 open questions。
- 形成可复用 Markdown 笔记。
- 将材料沉淀到 Zotero 和 Obsidian。

## 产品边界

已定义：

- 工作流
- 模块职责
- Markdown 输出格式
- Prompt 模板
- Obsidian note 规范
- Zotero metadata schema
- 未来 adapter 接口

未实现：

- 自动爬虫
- 真实 API 调用
- Zotero 数据库写入
- Obsidian 插件
- 自动系统综述检索

## Domain Expert Mode

可配置：

```text
domain_expert_mode: astronomy / biology / medicine / computer science / social science / economics / engineering / general
```

指定领域时，输出应采用该领域的证据标准和问题意识；未指定时，默认使用 general academic research 视角。
