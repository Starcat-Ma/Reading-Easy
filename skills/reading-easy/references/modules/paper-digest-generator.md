# Module: paper-digest-generator

## 定位

`paper-digest-generator` 用于从一个或多个学术平台的论文条目中生成 Markdown 中文论文速递。它是原 `paper-feishu-digest` 的通用化版本，不绑定飞书、arXiv 或任何单一平台。

## 支持的输入来源

当前 skill 定义 digest 工作流和输出格式，不强制实现真实爬虫。支持的输入可以来自：

- arXiv
- PubMed
- Semantic Scholar
- OpenAlex
- Crossref
- Google Scholar 手动导出的结果
- Zotero collection
- 用户手动粘贴的论文标题、链接和摘要
- 未来自定义爬虫或 API 工具

## 筛选条件

用户可设置：

- `field`
- `keywords`
- `date range`
- `source`
- `number of papers`
- `priority rule`
- `domain_expert_mode`

## 输出结构

```markdown
# Research Digest

## Scope
- Field:
- Keywords:
- Date range:
- Sources:
- Number of papers:
- Evidence level:

## Paper 1. 中文标题 / English Title

- Link:
- Source:
- Date:
- Authors:
- Field:
- Keywords:

### 中文摘要

### 一句话总结

### 为什么值得关注

### 适合谁读

### 阅读优先级
精读 / 速读 / 暂缓

### 推荐理由
```

## Module Rules

- 只做速递，不做完整深度精读。
- 如果只有 title 和 abstract，不要编造全文内容。
- 对“值得关注”的判断必须保守，并标注依据。
- 可以参考 arXiv 中文速递类网站的简洁结构，但不依赖任何特定网站。

## Future Interface Hooks

- `source_adapter`: 把平台数据转换为统一 metadata schema。
- `metadata_schema`: 标准论文元数据字段。
- `digest_output_template`: Markdown 输出模板。

这些接口是 future work，不代表当前已经实现真实爬虫或 API。
