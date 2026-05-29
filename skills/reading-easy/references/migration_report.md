# Migration Report

## 1. 原始 skill 中哪些内容被保留

保留并泛化了以下核心思想：

- `paper-deep-note` 的单篇论文结构化精读和阅读优先级判断。
- `survey-writer` 的主题综述、方法分类、方法演化和文献比较。
- `paper-feishu-digest` 的中文论文速递风格，但去除了飞书和 arXiv 绑定。
- `weekly-lab-update` 的周报整理能力，但扩展为适合所有科研类型。
- `research-gap-finder` 的问题 framing、gap 可信度和风险提示。
- 旧项目中反复强调的证据边界：不假装读过全文、不编造实验、不伪造结果。

## 2. 哪些模块被删除或弃用

以下模块不再纳入核心模块：

- `review-rebuttal`
- `experiment-log-summarizer`
- `benchmark-extractor`

处理方式：未删除原始目录；在新项目的 `deprecated/README.md` 中说明弃用原因。

## 3. 哪些模块被合并

`research-gap-finder` 合并到 `survey-writer`。

合并后 `survey-writer` 负责：

- open questions
- unresolved problems
- research gaps
- future directions
- possible proposal topics
- gap confidence and validation risks

## 4. 哪些模块被重命名

| 原模块 | 新模块 | 说明 |
|---|---|---|
| `paper-feishu-digest` | `paper-digest-generator` | 从飞书/arXiv 速递泛化为多来源论文速递 |
| `weekly-lab-update` | `weekly-research-reporter` | 从实验室周报泛化为通用科研周报 |
| `research-gap-finder` | merged into `research-topic-mapper` | 不再独立存在 |
| `paper-deep-note` | `paper-reading-decision` | 更直接体现阅读决策功能 |
| `survey-writer` | `research-topic-mapper` | 更直接体现研究主题地图功能 |
| `research-digest` | `paper-digest-generator` | 更直接体现论文速递生成功能 |
| `weekly-research-update` | `weekly-research-reporter` | 更直接体现周报生成功能 |
| `zotero-obsidian-note-maker` | `zotero-obsidian-note-maker` | 更直接体现 Zotero-Obsidian 笔记制作功能 |

## 5. 哪些内容被抽象化为 General Academic Research Skill

- 从 AI/NLP/LLM 默认领域抽象为跨学科科研工作流。
- 从 arXiv/飞书单平台速递抽象为 source adapter + metadata schema。
- 从实验室语境抽象为理论、计算、实验、观测、工程、医学和社会科学都可使用的 weekly research update。
- 从单个笔记模板抽象为 Zotero-Obsidian 知识管理桥接。

## 6. 哪些内容是新增设计

- `zotero-obsidian-note-maker` 模块。
- Zotero metadata schema。
- Obsidian paper note template。
- `docs/integration_design.md` adapter 设计。
- `docs/zotero_obsidian_workflow.md`。
- `docs/xiaohongshu_promotion.md`。
- GitHub 发布文档：README、LICENSE、CHANGELOG、CONTRIBUTING、roadmap、FAQ、limitations。
- 每个核心模块的 prompt 文件、template 文件和 example 文件。

## 7. 新旧目录结构对比

### Old

```text
academic-skills/
├── paper-deep-note/
├── survey-writer/
├── paper-feishu-digest/
├── research-gap-finder/
├── weekly-lab-update/
├── review-rebuttal/
├── experiment-log-summarizer/
├── benchmark-extractor/
├── tools/
├── README.md
└── skills-overview.md
```

### New

```text
general-academic-research-skill/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── docs/
├── modules/
├── prompts/
├── templates/
├── examples/
├── deprecated/
└── migration_report.md
```

## 8. 仍然存在的不确定问题

- 当前项目不是 Git 仓库，无法记录迁移提交。
- 新版本未实现真实 API adapter，只完成接口和文档设计。
- 旧 `paper-feishu-digest/scripts/arxiv_digest.py` 是否未来迁移为 `research-digest` 的 arXiv adapter，需要后续产品决策。
- 是否需要继续保留 `agents/openai.yaml` 这类 ChatGPT Skills UI 元数据，当前新目录未强制加入。
- 不同学科的 domain expert mode 还需要更多示例来校准表达风格。

## 9. 下一步建议

1. 为新目录初始化 Git 仓库或纳入现有 GitHub 仓库。
2. 决定是否添加 `agents/openai.yaml`。
3. 增加轻量校验脚本，检查模板 frontmatter、README 链接和必需文件。
4. 如果需要真实速递功能，将旧 arXiv 脚本重构为 `source_adapter/arxiv_adapter.py`。
5. 增加多学科真实用例，但保持匿名和不泄露个人研究信息。
