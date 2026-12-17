---
title: "ResourceQuota"
aliases:
  - "ResourceQuota 命名空间资源配额"
  - "ResourceQuota"
  - "ResourceQuota 资源配额"
  - "资源配额（ResourceQuota）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 4
---

# ResourceQuota · ResourceQuota 命名空间资源配额

> [!abstract] 一句话定义
> ResourceQuota 在指定命名空间级别强制实施聚合资源硬上限，限制该命名空间内所有工作负载累计消耗的 CPU、内存以及 PVC、Service 等对象数量。

## 核心要点
- **命名空间级总量约束**：强制限制命名空间内的累计 CPU（`requests.cpu` / `limits.cpu`）、累计内存（`requests.memory` / `limits.memory`）以及 `pods`、`services`、`persistentvolumeclaims` 等资源对象数量。
- **防止资源耗尽**：防止单个团队或命名空间过度消耗集群资源，保障多租户环境下的容量边界。
- **命令行快速创建**：`kubectl create quota <name> --hard=cpu=1,memory=1Gi,pods=10,services=5` 或 `kubectl create quota my-quota --hard=cpu=8,memory=16Gi --namespace=production`（`quota` 是 `resourcequota` 的别名）。
- **与单 Pod 限制配合**：命名空间配额与容器级 `resources.limits` 配合，可同时约束工作负载自身边界和命名空间整体容量。

```bash
kubectl create quota my-quota --hard=cpu=8,memory=16Gi,pods=20 --namespace=production
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆 LimitRange 与 ResourceQuota**：`LimitRange` 只约束单个 Pod/容器粒度，不控制命名空间聚合总量；`ResourceQuota` 才是命名空间级聚合上限。
> - **混淆 HPA 与 PDB**：HPA 按指标调整副本数，PDB 保障自愿中断期间的可用副本数，均不能限制命名空间总 CPU/内存消耗。
> - **混淆优先级与网络策略**：`PriorityClass` 只影响 Pod 调度优先级，`NetworkPolicy` 控制网络流量，均不能限制命名空间累计内存。
> - **跨平台对象与臆造术语**：`ClusterResourceQuota` 是 Red Hat OpenShift 特有的集群级配额对象，并非标准 Kubernetes 资源；`ResourceClass`、`NamespacePolicy` 不是合法的 K8s 配额 API 对象；单独的 `Namespace` 只是逻辑边界，不会自动执行配额。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Namespaces]] — ResourceQuota 以命名空间为作用域强制实施聚合上限
- **易混对比**：[[LimitRange]] — LimitRange 约束单个 Pod/容器的默认与最小/最大限制，ResourceQuota 约束命名空间总量
- **易混对比**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 调整副本数，不限制命名空间累计 CPU/内存消耗
- **相关概念**：[[Pod Disruption Budget (PDB)]] — 同属可用性与容量治理对象，但 PDB 管中断副本数而非资源用量

## 相关题目（共 4 题）
- [[02 - KCNA Practice Exam 2#Question 23|Exam 2 Q23]]：对命名空间内 CPU、内存、PVC 和 Service 数量实施聚合限制应使用 ResourceQuota
- [[02 - KCNA Practice Exam 2#Question 41|Exam 2 Q41]]：限制命名空间内所有 Pod 聚合内存上限的对象是 ResourceQuota
- [[04 - KCNA Practice Exam 4#Question 59|Exam 4 Q59]]：在 `production` 命名空间限制总 CPU 8 核、内存 16GiB 使用 ResourceQuota（可用 `kubectl create quota`）
- [[05 - KCNA Practice Exam 5#Question 61|Exam 5 Q61]]：ResourceQuota 专门限制指定命名空间内所有工作负载的累计内存消耗
