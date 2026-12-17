---
title: "Kubernetes Cluster Scalability Limits"
aliases:
  - "Kubernetes 集群规模上限"
  - "Maximum Pods per Node"
  - "单节点 Pod 数量上限"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 3
---

# Kubernetes Cluster Scalability Limits · Kubernetes 集群规模上限

> [!abstract] 一句话定义
> Kubernetes 官方已验证的单集群支持规模为最多 5,000 个节点和 150,000 个 Pod，单节点默认验证上限为 110 个 Pod（含系统 Pod）。

## 核心要点
- **单集群节点上限**：官方已验证规模数据为单集群最多 **5,000** 个节点。
- **单集群 Pod 上限**：同一规模口径下，单集群最多支持 **150,000** 个 Pod。
- **单节点 Pod 上限**：官方支持并验证的单节点最大 Pod 数为 **110**（包含系统 Pod），可通过 kubelet 的 `--max-pods` 参数调整。
- **边界含义**：这些数值是官方测试和支持规模的边界，不等于任意硬件与配置下都能稳定运行的保证；超出该规模的配置不受官方测试保证。

| 规模维度 | 官方验证上限 | 关键说明 |
| --- | --- | --- |
| 单集群节点数 | 5,000 | 超出不受官方验证保证 |
| 单集群 Pod 总数 | 150,000 | 含各命名空间业务与系统 Pod |
| 单节点 Pod 数 | 110（含系统 Pod） | kubelet `--max-pods` 可调 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **数值记忆准确**：节点选项 2,000 低于已验证阈值，8,000 和 12,000 超出支持口径；Pod 选项 120,000 低于上限，180,000 和 220,000 超出官方测试规模。
> - **单节点 110 含系统 Pod**：90 低于上限；120 和 140 超出验证测试支持范围；调高 `--max-pods` 不代表官方验证保证。

## 知识图谱关联
- **基础依赖**：[[etcd]] — 集群规模上限受 etcd 存储性能与 API Server 处理能力约束
- **相关概念**：[[kubelet]] — `--max-pods` 参数控制单节点可运行的 Pod 数量
- **易混对比**：[[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]] — Cluster Autoscaler 可自动扩充节点，但仍受单集群规模上限约束

## 相关题目（共 3 题）
- [[05 - KCNA Practice Exam 5#Question 40|Exam 5 Q40]]：Kubernetes 单集群 Pod 总数的官方验证上限是 150,000。
- [[05 - KCNA Practice Exam 5#Question 42|Exam 5 Q42]]：Kubernetes 单集群支持的最大节点数是 5,000。
- [[01 - KCNA Practice Exam 1#Question 58|Exam 1 Q58]]：Kubernetes 单节点允许的最大 Pod 数（含系统 Pod）是 110。
