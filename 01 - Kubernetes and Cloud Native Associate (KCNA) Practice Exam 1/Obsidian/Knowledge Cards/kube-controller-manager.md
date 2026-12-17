---
title: "kube-controller-manager"
aliases:
  - "kube-controller-manager 控制器管理器"
  - "Kubernetes Controller Manager"
  - "Kubernetes 控制器管理器"
  - "Node Controller Pod Eviction and Self-Healing"
  - "Node Controller 驱逐机制与自愈"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 3
---

# kube-controller-manager · kube-controller-manager 控制器管理器

> [!abstract] 一句话定义
> `kube-controller-manager` 在控制平面运行多个控制器（control loops），持续将集群实际状态调谐（reconcile）至用户声明的期望状态，并在节点失联时通过驱逐与重建实现自愈。

## 核心要点
- **调谐期望状态**：持续监听集群状态，将实际状态（actual state）向配置中声明的期望状态（desired state）调谐，确保部署的应用符合指定配置。
- **集群级自动化运维**：负责副本数维持（如 Deployment/ReplicaSet 控制器）、节点生命周期管理、端点维护等集群范围控制逻辑，而非单次调度或单节点容器操作。
- **Node Controller 默认驱逐超时**：当节点不可达（unreachable）时，默认等待 **5 分钟**（`--pod-eviction-timeout=5m0s`）才会驱逐该节点上的 Pod，兼顾避免短暂网络抖动误驱逐与宕机后的及时恢复。
- **自愈重建**：Pod 被驱逐后，工作负载控制器会维持期望副本数，在健康的可用节点上重新调度并启动替代 Pod，而不是永久删除或卡在 `Terminating`。
- **注意区分 `cloud-controller-manager`**：云厂商相关的节点、路由、负载均衡与云盘控制逻辑由独立的 `cloud-controller-manager` 负责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **误把 etcd 当主动执行者**：`etcd` 只是被动存储状态的分布式键值库，不具备主动监控和强制执行配置的能力。
> - **混淆 Scheduler 与 Controller**：`kube-scheduler` 只在 Pod 创建时做一次节点选择；`kube-controller-manager` 持续循环调谐集群状态。
> - **混淆节点级与集群级职责**：`kubelet` 只管本节点的 Pod/容器生命周期，不负责集群级应用配置调谐。
> - **记错驱逐参数**：默认超时是 5 分钟（不是 1、2 或 10 分钟）；节点失联后 Pod 会被控制器自动重建到健康节点，而非仅标记为 Failed 不再恢复。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 控制器通过 API Server 监听对象变化并写回期望状态
- **基础依赖**：[[etcd]] — 集群状态的实际存储位置，供控制器比对实际状态与期望状态
- **相关概念**：[[Kubernetes Workload Controllers]] — 由控制器管理器承载的具体工作负载控制循环
- **相关概念**：[[Pod Disruption Budget (PDB)]] — 约束节点维护驱逐时的可用副本底线
- **易混对比**：[[kube-scheduler]] — 调度器只做一次性节点选择，控制器负责持续调谐与自愈

## 相关题目（共 3 题）
- [[04 - KCNA Practice Exam 4#Question 1|Exam 4 Q1]]：`kube-controller-manager` 持续确保应用符合指定配置（调谐期望状态）
- [[03 - KCNA Practice Exam 3#Question 28|Exam 3 Q28]]：节点不可达导致 Pod 被驱逐后，自愈机制会在健康节点重新调度重建
- [[03 - KCNA Practice Exam 3#Question 30|Exam 3 Q30]]：Node Controller 在驱逐不可达节点 Pod 前默认等待 5 分钟
