---
type: research-topic-mapper
title: Survey Framework for Wearable Sensors in Sleep Research
field: medicine / engineering
topic: wearable sensors for sleep disorder screening
tags:
  - survey
  - literature-review
status: draft
created: 2026-05-29
updated: 2026-05-29
---

# Survey Writer Output

## 1. Topic Definition
- Topic: Wearable sensors for sleep disorder screening
- Field: Medicine / biomedical engineering
- Scope: Early screening and monitoring, not clinical diagnosis replacement
- Time range: Not specified
- Main keywords: wearable sensors, sleep disorder, screening, physiological signals

## 2. Core Research Question

可穿戴设备采集的低成本、长期、非侵入式信号，能否可靠支持睡眠障碍的早期筛查和持续监测？

## 3. Why This Question Matters

传统睡眠监测通常成本高、场景受限。可穿戴设备可能扩大筛查覆盖面，但其信号质量、临床有效性和误报风险需要严格评估。

## 4. Branch Questions

| Branch Question | Why It Emerged | Required Data | Common Methods | Current Limitations |
|---|---|---|---|---|
| 哪些信号最有诊断相关性？ | 设备可采集信号有限 | 心率、运动、血氧、睡眠日志 | 特征工程、时序模型 | 信号噪声与设备差异 |
| 居家数据能否替代实验室数据？ | 真实环境更可扩展 | 长期居家监测与临床标注 | 监督学习、域适配 | 标注成本高 |
| 如何减少误报？ | 筛查误报会增加医疗负担 | 多中心样本、随访结果 | 校准、阈值优化 | 泛化性不稳定 |

## 5. Data Landscape

需要临床参考标准、居家长期监测、跨设备数据和人群差异数据。

## 6. Method Landscape

| Method | Core Idea | Historical Role | Strengths | Limitations | Typical Use Cases |
|---|---|---|---|---|---|
| Rule-based scoring | 根据阈值判断风险 | 早期可解释方案 | 简单透明 | 泛化弱 | 初步筛查 |
| Classical ML | 从手工特征预测风险 | 连接信号与标签 | 数据需求适中 | 特征依赖强 | 小中型数据 |
| Deep sequence models | 学习时序模式 | 近期主流方向 | 可处理复杂模式 | 需要大量标注 | 大规模监测 |

## 10. Open Questions

- 可穿戴筛查结果如何与临床诊断流程衔接？
- 不同设备的数据是否可比较？
- 长期监测中的行为变化如何影响模型判断？

## 12. Potential Research Gaps

| Gap Candidate | Why It Matters | Evidence | Confidence | Validation Needed | Risk |
|---|---|---|---|---|---|
| 跨设备泛化评估 | 真实使用设备多样 | 主题逻辑支持 | Medium | 需要多设备数据 | 可能已有厂商研究未公开 |
| 居家长期监测误报分析 | 影响临床可用性 | 需要更多文献 | Possible | 随访和专家标注 | 数据获取难 |

## 14. Suggested Reading Strategy

先读综述和临床指南，再读数据集论文，最后读模型和部署研究。
