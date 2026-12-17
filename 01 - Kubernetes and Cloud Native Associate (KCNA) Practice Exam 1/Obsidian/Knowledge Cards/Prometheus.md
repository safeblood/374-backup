---
title: "Prometheus"
aliases:
  - "Prometheus 监控告警系统"
  - "Prometheus TSDB and Architecture"
  - "Prometheus 架构与 TSDB"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 2
---

# Prometheus · Prometheus 监控告警系统

> [!abstract] 一句话定义
> Prometheus 是 CNCF 毕业的云原生监控系统，通过 HTTP 主动抓取指标，以本地时间序列数据库存储样本，并结合规则与 Alertmanager 提供告警。

## 核心要点
- 常用 pull/scrape 模型定期从 exporter 和应用的 HTTP 端点采集样本，也支持服务发现和多种集成方式。
- 内置 TSDB 将样本按时间序列持久化到本地磁盘，通过标签索引和分块压缩实现高效查询、存储与 retention 管理。
- 架构职责需区分：scrape 子系统负责 HTTP 采集，rules 引擎负责记录和告警规则计算，Alertmanager 负责告警分组、去重、静默与通知。
- PromQL 可查询和聚合指标；Grafana 通常用于可视化，不是 Prometheus 内置存储的组成部分。
- 在 Kubernetes 中广泛用于集群、节点、工作负载和应用性能监控。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 内置 TSDB 的核心是存储、索引和保留时间序列，不负责 HTTP 抓取、规则评估、通知发送或图表渲染。
> - Prometheus 的告警规则计算与 Alertmanager 的实际通知发送是不同组件职责。
> - Envoy 是流量代理，Istio 是服务网格，Helm 是应用包管理器，均不以监控告警为核心。

## 知识图谱关联
- **相关概念**：[[Prometheus Metric Types]] — 决定采集样本应如何表达计数、瞬时值与分布。
- **相关概念**：[[Grafana]] — 将 Prometheus 等指标数据构建为可视化仪表板。
- **相关概念**：[[kube-state-metrics]] — 为 Prometheus 提供 Kubernetes 对象状态指标。
- **易混对比**：[[Cloud Native Observability]] — Prometheus 主要覆盖 Metrics，完整可观测性还包括日志与链路追踪。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 23|Exam 1 Q23]]：识别提供云原生监控与告警能力的 CNCF 项目 Prometheus。
- [[02 - KCNA Practice Exam 2#Question 17|Exam 2 Q17]]：区分 Prometheus 内置 TSDB 的存储索引职责与抓取、告警、可视化职责。
