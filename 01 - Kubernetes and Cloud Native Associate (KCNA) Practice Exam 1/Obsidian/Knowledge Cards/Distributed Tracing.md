---
title: "Distributed Tracing"
aliases:
  - "分布式链路追踪与 OpenTelemetry"
  - "分布式链路追踪"
  - "Distributed Tracing and OpenTelemetry"
  - "分布式追踪与 OpenTelemetry"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 2
---

# Distributed Tracing · 分布式链路追踪与 OpenTelemetry

> [!abstract] 一句话定义
> 分布式链路追踪通过上下文传播和 Span 记录请求跨服务的完整路径、依赖与耗时，OpenTelemetry 则提供应用层埋点、采集和导出的开放标准。

## 核心要点
- 从用户请求入口到前端、后端和下游服务串联调用链，帮助定位跨服务延迟、错误和性能瓶颈。
- 通过 `trace_id` 关联同一请求，通过 `span_id`、父子关系和时间戳描述各组件操作。
- OpenTracing 与 OpenTelemetry 主要面向**应用层（Application Layer）**可观测性，通过 API/SDK 或自动埋点采集追踪数据，并可统一处理指标和日志信号。
- OpenTelemetry 支持将数据导出到不同后端；Jaeger、Zipkin 等可承担追踪后端、存储和可视化职责。
- Envoy 等服务网格代理能自动生成和转发 Span，但容器编排器本身不提供完整的端到端业务请求追踪。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - CI/CD 负责构建测试部署自动化，不是提供请求全链路可见性的类别。
> - Service Mesh 聚焦服务间通信与安全，虽可集成追踪，但不等同于专门的分布式追踪工具类别。
> - OpenTracing/OpenTelemetry 的主要目标不是服务器基础设施层、纯网络协议层或底层数据库存储系统。
> - Envoy 能生成追踪数据，但 Span 聚合与调用链查询需要 Jaeger 等后端。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Observability]] — Traces 是理解跨服务请求路径的可观测性信号。
- **相关概念**：[[Envoy Proxy]] — 可作为数据平面产生和转发 Span。
- **相关概念**：[[Service Mesh]] — 与服务网格的遥测和流量治理能力互补。
- **易混对比**：[[Prometheus]] — Prometheus 聚合数值指标，不直接呈现单请求完整调用链。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 12|Exam 1 Q12]]：选择提供微服务请求端到端可见性的分布式链路追踪。
- [[02 - KCNA Practice Exam 2#Question 11|Exam 2 Q11]]：识别 OpenTracing 与 OpenTelemetry 主要面向应用层可观测性。
