---
title: "Metrics Server (metrics.k8s.io)"
aliases:
  - "Metrics Server 与指标 API"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 1
---

# Metrics Server (metrics.k8s.io) · Metrics Server 与指标 API

> [!abstract] 一句话定义
> Metrics Server 通过 `metrics.k8s.io` API group 提供集群节点和 Pod 的实时 CPU、内存用量指标，是 `kubectl top` 和 HPA 默认的数据来源。

## 核心要点
- **核心职责**：Metrics Server 提供 `metrics.k8s.io` API group，用于查询集群中节点和 Pod 的 CPU、内存使用指标。
- **下游消费者**：该 API 是 `kubectl top` 命令和 Horizontal Pod Autoscaler（HPA）进行资源扩缩容决策的数据来源。
- **干扰 API group 辨析**：`stats.k8s.io` 对应 kubelet summary API 底层统计，不是集群级资源指标查询接口；`monitoring.k8s.io` 和 `resources.k8s.io` 均非标准 Kubernetes API group。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **API group 名称**：查询 CPU/内存资源指标必须可用的 API group 是 `metrics.k8s.io`。
> - **stats.k8s.io 不是集群指标 API**：它是 kubelet summary API 的底层统计路径，不能作为集群级 Metrics API 的替代品。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — Metrics Server 从各节点 kubelet 采集资源使用数据
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 依赖 metrics.k8s.io 获取 CPU/内存利用率
- **易混对比**：[[kube-state-metrics]] — Metrics Server 采集实际资源用量，kube-state-metrics 暴露 K8s 对象状态指标

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 64|Exam 1 Q64]]：集群中查询 CPU 和内存资源指标必须可用的 API group 是 metrics.k8s.io。
