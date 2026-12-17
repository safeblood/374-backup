---
title: "Envoy Proxy"
aliases:
  - "Envoy 高性能代理"
  - "Envoy"
  - "Envoy 轻量级代理"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 2
---

# Envoy Proxy · Envoy 高性能代理

> [!abstract] 一句话定义
> Envoy 是 CNCF 毕业的高性能 L4/L7 开源代理，常作为服务网格数据平面处理微服务间流量、负载均衡、韧性与可观测性。

## 核心要点
- 提供服务发现、负载均衡、路由、超时、重试和熔断（circuit breaking）等能力，可处理四层和七层流量。
- 常作为 **Sidecar** 随应用 Pod 部署，与 Istio 等控制平面配合，将流量管理从业务代码中解耦。
- 可生成访问日志和链路追踪数据，并转发给 Jaeger、Zipkin 等后端；Envoy 本身不负责聚合 Span 或提供分布式追踪 UI。
- Envoy 于 2018 年成为 CNCF Graduated 项目，也可用于 API 网关和 ingress 等场景，但核心定位是通用高性能代理。
- Kubernetes 的 Pod 调度由 kube-scheduler 负责，集群 DNS 服务发现通常由 CoreDNS 提供，均不是 Envoy 的控制平面职责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Envoy 是毕业项目而非孵化项目；其成熟度与核心流量代理定位应分开记忆。
> - Prometheus 负责指标采集和告警，Grafana 负责可视化，Fluentd 负责日志采集，都不是本题所指的流量代理。
> - Envoy 可以输出追踪数据，但不能替代 Jaeger/Zipkin 的 Span 聚合与链路查询能力。
> - “只能用作 API 网关”或“负责调度与服务发现”都缩小或混淆了它的职责。

## 知识图谱关联
- **基础依赖**：[[Service Mesh]] — Envoy 常作为服务网格的数据平面代理。
- **相关概念**：[[Sidecar Pattern]] — 以同 Pod 代理方式接管应用出入站流量。
- **相关概念**：[[Distributed Tracing]] — Envoy 可产生 Span，需配合后端完成端到端分析。
- **易混对比**：[[Prometheus]] — Prometheus 管指标监控，Envoy 管网络流量。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 51|Exam 1 Q51]]：识别用于微服务间流量管理的轻量级代理 Envoy。
- [[04 - KCNA Practice Exam 4#Question 32|Exam 4 Q32]]：综合判断 Envoy 的毕业项目、L4/L7 数据平面代理及追踪边界。
