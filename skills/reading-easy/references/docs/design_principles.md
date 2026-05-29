# Design Principles

## 1. Evidence First

所有输出必须基于用户提供的材料。没有全文就不能假装读过全文；没有文献列表就不能声称完成系统综述。

## 2. Structured Markdown

默认输出 Markdown，优先使用标题、列表、表格和 YAML frontmatter，方便进入 Obsidian、GitHub 和知识库。

## 2.1 File-first Output

默认交付形式是 `.md` 文件，而不是聊天框长文。完整内容写入文件；聊天回复只保留文件路径、文件用途、3-5 条摘要和下一步建议。只有用户明确要求“直接在聊天里输出”时，才在聊天中贴全文。

## 3. General Before Domain-Specific

核心模块保持跨学科通用。领域差异通过 `domain_expert_mode` 和用户输入来调节。

## 4. Research Gap As Hypothesis

Research gap 不是口号。每个 gap 都应说明证据、可信度、验证方式和风险。

## 5. No Platform Lock-In

`paper-digest-generator` 不绑定 arXiv、飞书或任何平台。Zotero、Obsidian、OpenAlex、PubMed 等都通过 schema 和 adapter 接入。

## 6. Assist, Do Not Substitute

本 skill 辅助阅读、整理、比较和思考，不代写论文，不伪造学术贡献，不替代导师、同行评审或原始文献核查。
