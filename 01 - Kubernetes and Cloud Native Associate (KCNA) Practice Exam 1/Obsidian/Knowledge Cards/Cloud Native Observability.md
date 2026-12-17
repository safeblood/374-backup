---
title: "Cloud Native Observability"
aliases:
  - "云原生可观测性三大支柱"
  - "Observability Three Pillars"
  - "可观测性三大支柱（Logs、Metrics、Traces）"
  - "Telemetry Signals (Traces, Logs, Metrics, Events)"
  - "遥测信号（Traces、Logs、Metrics、Events）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 2
---

# Cloud Native Observability · 云原生可观测性三大支柱

> [!abstract] 一句话定义
> 可观测性是通过分析系统外部输出理解其内部状态的能力，经典三大数据支柱为 Logs、Metrics 和 Traces，并可结合 Events 等遥测信号。

## 核心要点
- **Logs（日志）**记录带时间戳的离散事件和详细上下文，适合查看具体错误与运行过程。
- **Metrics（指标）**以可聚合的数值时序衡量响应时间、错误率、吞吐量和资源使用，适合趋势分析与告警。
- **Traces（链路追踪）**通过 Span 与上下文传播记录单个请求跨服务的完整路径、依赖和耗时，便于定位跨服务瓶颈。
- **Events（事件）**表示重大状态变化或用户动作，但通常不具备 Trace 那样的跨组件调用链上下文。
- 性能、可靠性、可扩展性是系统质量属性；配置、优化、自动化、安全与合规是管理或治理活动，均不是三大数据支柱。
- 可观测性不仅是收集数据，还包括关联信号、形成上下文并支持对未知问题的探索。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要把 Performance/Reliability/Scalability 或 Configuration/Optimization/Automation 当作三大支柱。
> - Metrics 适合聚合数值趋势，Logs 偏离散消息，Events 偏状态变化，只有 Traces 专责请求跨服务完整路径。
> - 收集遥测不等于自动获得可观测性，还需要有效关联、查询和告警。

## 知识图谱关联
- **相关概念**：[[Distributed Tracing]] — 提供 Traces 的采集、传播和可视化分析。
- **相关概念**：[[Prometheus]] — 提供 Metrics 的采集、时序存储和告警。
- **相关概念**：[[Grafana]] — 将不同来源的遥测信号组织为可分析视图。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 使用可观测性度量 SLI、驱动告警和事件响应。

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 27|Exam 3 Q27]]：识别记录请求跨服务完整路径的 Traces 遥测信号。
- [[04 - KCNA Practice Exam 4#Question 25|Exam 4 Q25]]：考查 Logs、Metrics、Traces 三大可观测性支柱。
