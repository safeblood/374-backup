---
title: "Grafana"
aliases:
  - "Grafana 可视化平台"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 1
---

# Grafana · Grafana 可视化平台

> [!abstract] 一句话定义
> Grafana 是支持多数据源的可视化与仪表板平台，常与 Prometheus 配合，将指标和日志等数据展示为图表并辅助分析。

## 核心要点
- 可连接 Prometheus、日志后端、数据库等多种数据源，构建可定制的仪表板和可视化界面。
- 支持图表、变量、仪表盘模板与告警集成，便于跨组件观察趋势、比较异常和定位问题。
- Prometheus 主要承担指标采集、时序存储和告警计算，Grafana 更侧重查询展示与分析。
- Grafana 并非只支持 Prometheus，其价值在于统一呈现不同来源的运维和观测数据。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Jenkins 是 CI/CD 工具，Docker 是容器化平台，都不能替代 Grafana 的数据可视化能力。
> - Kubernetes Dashboard 是集群资源管理和基础监控界面，不等同于面向多数据源的通用可观测性仪表板。
> - Grafana 不负责代替 Prometheus 的 TSDB 抓取和存储职责。

## 知识图谱关联
- **相关概念**：[[Prometheus]] — 提供 Grafana 常用的指标数据源。
- **相关概念**：[[Prometheus Metric Types]] — 指标语义决定仪表板应采用的增长率、分位数或瞬时值展示方式。
- **相关概念**：[[kube-state-metrics]] — 提供可展示的 Kubernetes 对象状态指标。
- **相关概念**：[[Cloud Native Observability]] — Grafana 是多信号分析与呈现的一环。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 20|Exam 5 Q20]]：识别常与 Prometheus 配合进行数据可视化和分析的 Grafana。
