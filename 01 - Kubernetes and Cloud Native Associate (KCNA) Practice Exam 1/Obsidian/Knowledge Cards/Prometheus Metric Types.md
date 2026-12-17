---
title: "Prometheus Metric Types"
aliases:
  - "Prometheus 指标类型"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 3
---

# Prometheus Metric Types · Prometheus 指标类型

> [!abstract] 一句话定义
> Prometheus 的四种官方客户端指标类型是 Counter、Gauge、Histogram 和 Summary，分别适合累计量、可增减瞬时值以及观测值分布分析。

## 核心要点
- **Counter**：累计计数，通常单调递增，进程重启等场景可重置；适合请求总数、错误总数和任务完成数，可配合 `rate()` 计算速率。
- **Gauge**：表示可升可降的当前瞬时值，适合队列长度、温度、内存使用量、CPU/内存使用率。
- **Histogram**：将观测值按 bucket 分桶计数，可计算分布和近似分位数，常用于请求延迟。
- **Summary**：在客户端计算观测值总和、计数和分位数，适合客户端侧延迟摘要。
- 计时和延迟需求通常选择 Histogram 或 Summary；表示当前待处理队列深度应选 Gauge，而不是只增 Counter。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - `Timer` 不是 Prometheus 官方四种指标类型之一。
> - `rate()` 是 PromQL 查询函数，不是指标类型；它通常用于计算 Counter 的每秒增长率。
> - Counter 不能表示会下降的队列长度，Histogram/Summary 也不是表示单一瞬时可增减值的普通 Gauge。
> - Summary 与 Histogram 都能分析分布，但实现与分位数计算方式不同。

## 知识图谱关联
- **基础依赖**：[[Prometheus]] — 指标类型由 Prometheus 采集、存储并通过 PromQL 查询。
- **相关概念**：[[Grafana]] — 将不同类型的指标趋势与分布进行可视化。
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — 可依据合适的指标理解工作负载，但队列深度需选用恰当类型。
- **易混对比**：[[Cloud Native Observability]] — 指标类型只解决 Metrics 的表达，不等同于完整可观测性。

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 14|Exam 1 Q14]]：识别 Counter、Gauge、Histogram、Summary 四种官方指标类型。
- [[02 - KCNA Practice Exam 2#Question 15|Exam 2 Q15]]：为可增可减的待处理队列长度选择 Gauge。
- [[05 - KCNA Practice Exam 5#Question 18|Exam 5 Q18]]：为温度、内存等任意增减瞬时值选择 Gauge。
