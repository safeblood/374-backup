---
title: "Kubernetes Autoscaling (HPA, VPA, CA, KEDA)"
aliases:
  - "Kubernetes 自动伸缩体系（HPA/VPA/CA/KEDA）"
  - "Kubernetes Autoscaling"
  - "Kubernetes 自动伸缩（HPA、VPA、CA 与 KEDA）"
  - "Cluster Autoscaler"
  - "Cluster Autoscaler 集群自动扩容器"
  - "KEDA Event-Driven Autoscaling"
  - "KEDA 事件驱动自动扩缩容"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/scheduling
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Scheduling"
question_count: 4
---

# Kubernetes Autoscaling (HPA, VPA, CA, KEDA) · Kubernetes 自动伸缩体系（HPA/VPA/CA/KEDA）

> [!abstract] 一句话定义
> Kubernetes 自动伸缩体系按维度分工：HPA 调 Pod 副本数、VPA 调单 Pod 资源规格、Cluster Autoscaler 调节点数量、KEDA 基于外部事件驱动伸缩并支持缩容到 0。

## 核心要点
- **四大伸缩组件分工**：HPA 根据指标调整工作负载副本数；VPA 动态调整单个 Pod 内容器的 CPU/内存 `requests` 和 `limits`；Cluster Autoscaler（CA）根据节点资源余量增减集群节点；KEDA 基于外部事件源驱动伸缩。
- **缩容到 0**：KEDA 支持将工作负载缩容到 0 个 Pod；标准 HPA 受 `minReplicas` 限制，不能缩容到 0。
- **KEDA 核心机制**：KEDA（Kubernetes Event-driven Autoscaling）使用自定义资源 `ScaledObjects`（CRD）定义目标工作负载、外部触发器（如消息队列长度、HTTP 请求速率）及阈值，并可与 HPA 配合将外部事件指标转换为扩缩容信号。
- **Cluster Autoscaler 定位**：确保有足够节点资源运行 Pod，并在需求降低时减少节点，不直接调整 Pod 规格或副本数。

| 组件 | 调整对象 | 触发依据 | 缩容到 0 |
| --- | --- | --- | --- |
| HPA | 工作负载副本数 | CPU/内存或自定义指标 | 否（受 minReplicas 限制） |
| VPA | 单 Pod 容器 CPU/内存 | 历史与实时资源用量 | 否 |
| Cluster Autoscaler | 集群节点数量 | 节点资源余量 / 待调度 Pod | 否 |
| KEDA | 工作负载副本数 | 外部事件源（队列、HTTP 等） | 是 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **四者不可混为一谈**：HPA 扩副本、VPA 调单 Pod 资源、CA 调节点、ResourceQuota 管命名空间资源总量上限。
> - **HPA 不能缩到 0**：受 `minReplicas` 约束，支持 scale-to-zero 的是 KEDA。
> - **KEDA 的 CRD 名称**：是 `ScaledObjects`，不是 NodeScaler、StorageScaler 或 PerformanceScaler；KEDA 也不负责节点健康、存储管理或通用集群性能监控。
> - **PDB 不管扩缩容**：PDB 只限制自愿中断时的副本可用性。

## 知识图谱关联
- **基础依赖**：[[Horizontal vs Vertical Scaling]] — 自动伸缩体系按扩展维度分为水平（HPA）、垂直（VPA）与节点容量（CA）
- **相关概念**：[[CustomResourceDefinition (CRD)]] — KEDA 通过 ScaledObjects CRD 扩展 Kubernetes API
- **易混对比**：[[ResourceQuota]] — ResourceQuota 是命名空间静态资源上限，不是自动伸缩控制器

## 相关题目（共 4 题）
- [[02 - KCNA Practice Exam 2#Question 32|Exam 2 Q32]]：负责动态自动调整 Pod CPU 和内存资源规格的是 Vertical Pod Autoscaler（VPA）。
- [[02 - KCNA Practice Exam 2#Question 34|Exam 2 Q34]]：具备将工作负载缩容到 0 个 Pod 能力的自动伸缩方案是 KEDA。
- [[03 - KCNA Practice Exam 3#Question 35|Exam 3 Q35]]：KEDA 通过自定义资源 ScaledObjects 定义外部事件源指标与阈值，实现事件驱动的自动扩缩容。
- [[05 - KCNA Practice Exam 5#Question 33|Exam 5 Q33]]：根据工作负载需求自动调整集群节点数量的组件是 Cluster Autoscaler。
