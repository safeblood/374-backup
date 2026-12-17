---
title: "kube-state-metrics"
aliases:
  - "kube-state-metrics 集群状态指标"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 1
---

# kube-state-metrics · kube-state-metrics 集群状态指标

> [!abstract] 一句话定义
> kube-state-metrics 从 Kubernetes API 获取对象信息，并以 Prometheus 文本格式暴露 Deployment、Pod、Node 等集群资源的状态指标。

## 核心要点
- 通过访问 Kubernetes API 获取资源对象，转换为 `kube_*` 形式的 Prometheus 指标，供监控系统抓取。
- 可反映副本数、Pod 阶段、节点条件和资源对象状态，例如 `kube_deployment_status_replicas`。
- 关注的是 Kubernetes 对象的期望与实际状态，而不是直接采集容器内部性能或网络数据包。
- 常与 Prometheus 和 Grafana 组合，用于判断副本不足、Pod 异常和节点状态变化。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不负责有状态应用部署或 PV 管理，也不负责跨节点负载均衡和自动扩缩容决策。
> - 不以监控 Pod 间网络流量为主要目的；网络流量需要其他 exporter 或网络观测工具。
> - Metrics Server 主要提供资源用量指标，kube-state-metrics 提供对象状态指标，两者用途不同。

## 知识图谱关联
- **相关概念**：[[Prometheus]] — 抓取并存储 kube-state-metrics 暴露的指标。
- **易混对比**：[[Metrics Server (metrics.k8s.io)]] — Metrics Server 偏 CPU/内存用量，kube-state-metrics 偏对象状态。
- **相关概念**：[[Deployment]] — Deployment 副本和滚动状态是其典型监控对象。
- **相关概念**：[[Cloud Native Observability]] — 为可观测性提供集群资源状态维度。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 10|Exam 1 Q10]]：识别通过 Kubernetes API 暴露集群对象状态的 kube-state-metrics。
