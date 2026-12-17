---
title: "DaemonSet"
aliases:
  - "DaemonSet 守护进程集"
  - "DaemonSet"
  - "DaemonSets"
  - "守护进程集（DaemonSet）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 5
---

# DaemonSet · DaemonSet 守护进程集

> [!abstract] 一句话定义
> DaemonSet 确保集群中每个节点（或匹配选择器规则的选定节点）上都自动运行一个指定的 Pod 副本，并随节点的新增或移除自动创建或回收实例。

## 核心要点
- **每节点单实例保证**：默认确保每个工作节点上运行一个 Pod 副本；可通过 `nodeSelector` 或节点亲和性（nodeAffinity）限定特定节点子集（如仅 GPU 节点或特定可用区节点）。
- **随节点扩缩自动覆盖**：集群新增节点（包括 Cluster Autoscaler 水平扩容或节点池弹性伸缩）时，DaemonSet 控制器自动在新节点上创建 Pod；节点被移除时对应 Pod 自动清理。
- **典型应用场景**：日志采集器（Fluent Bit/Fluentd）、节点监控代理（node-exporter）、实时安全扫描代理、网络组件（如 `kube-proxy`、CNI 插件）等基础设施守护进程。
- **与业务副本数解耦**：副本总数由节点数量决定，而非像 Deployment 那样按业务负载指定任意副本数；可通过污点容忍（Tolerations）覆盖控制平面节点等污点节点。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **与 Deployment/ReplicaSet 混淆**：Deployment/ReplicaSet 只保证指定副本总数而不保证每节点一个实例，也不会随新节点加入自动增加副本；需要每节点覆盖时应选 DaemonSet。
> - **通用特性误作核心优势**：自动回滚是 Deployment 的能力；`resources.requests/limits` 资源限制是所有工作负载通用特性，并非 DaemonSet 独有或区别于 Deployment 的主要理由。
> - **与 StatefulSet/Job 混淆**：为每个 Pod 分配独立持久卷是 StatefulSet 的特征；服务发现由 Service 负责；Job 执行有限任务并运行至完成，不维持每节点常驻代理。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — DaemonSet 通过 Pod 模板在每个目标节点上实例化守护 Pod
- **相关概念**：[[Node Selection and Node Affinity]] — 用于将 DaemonSet 限定在匹配的节点子集上
- **相关概念**：[[Kubernetes Cluster Scalability Limits]] — 节点自动扩缩容时 DaemonSet 自动覆盖新节点
- **易混对比**：[[Deployment]] — Deployment 保证指定副本数，DaemonSet 保证每节点一个实例
- **易混对比**：[[StatefulSet]] — StatefulSet 为每实例绑定独立持久卷，DaemonSet 面向无状态节点级代理

## 相关题目（共 5 题）
- [[04 - KCNA Practice Exam 4#Question 27|Exam 4 Q27]]：部署监控代理时 DaemonSet 能保证每个节点自动运行一个实例并覆盖新节点
- [[04 - KCNA Practice Exam 4#Question 53|Exam 4 Q53]]：需要确保集群每个节点都运行一个 Pod 实例时应使用 DaemonSet
- [[05 - KCNA Practice Exam 5#Question 32|Exam 5 Q32]]：混合云环境下要求每台节点（含自动扩容新增节点）自动运行安全扫描代理应使用 DaemonSet
- [[05 - KCNA Practice Exam 5#Question 41|Exam 5 Q41]]：在所有工作节点（含水平扩展新增节点）上自动实例化安全策略 Pod 由 DaemonSet 保证
- [[02 - KCNA Practice Exam 2#Question 49|Exam 2 Q49]]：相比 Deployment，DaemonSet 的主要优势是每节点运行一个副本并随节点增减自动调整
