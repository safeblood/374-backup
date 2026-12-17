---
title: "StatefulSet"
aliases:
  - "StatefulSet 有状态副本集"
  - "StatefulSet"
  - "StatefulSets"
  - "有状态副本集（StatefulSet）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 5
---

# StatefulSet · StatefulSet 有状态副本集

> [!abstract] 一句话定义
> StatefulSet 是为有状态工作负载（如数据库、消息队列）设计的控制器，为每个 Pod 提供稳定唯一的网络身份、独立持久卷以及有序的部署、扩缩容和终止管理。

## 核心要点
- **稳定可预测的身份**：为每个副本生成带序号的稳定 Pod 名与主机名（如 `app-0`、`app-1`），配合 `spec.serviceName` 指向的 Headless Service 实现稳定的 DNS 标识，Pod 重建或重新调度后身份不变。
- **独立持久化存储**：通过 `spec.volumeClaimTemplates` 为每个副本动态创建独立的 PVC 并绑定持久卷（PV），避免多实例共享存储冲突，重启或迁移后仍挂载原数据卷。
- **有序生命周期管理**：默认按序号顺序启动（`app-0` → `app-1`）、逆序终止（`app-2` → `app-1`），并支持有序扩缩容，降低分布式节点同时重启引发状态冲突（如脑裂 split-brain）的风险。
- **与 Deployment 的共性**：两者的 Pod 模板（`spec.template`）使用完全相同的容器规范结构，所有副本的容器定义一致；区别主要在于生命周期顺序、网络身份与存储管理方式。
- **无状态与有状态选型**：无状态 Web 应用用 Deployment，每节点代理用 DaemonSet，一次性批处理用 Job/CronJob；数据库等有状态应用用 StatefulSet。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **控制器选型混淆**：故障重启和副本扩缩容是 Deployment 等控制器通用能力，并非 StatefulSet 独有；跨可用区分布由拓扑分布约束（Topology Spread Constraints）等调度特性实现，而非 StatefulSet 本身。
> - **与 PDB/HPA 混淆**：PDB 管理自愿中断期间的可用性，HPA 按指标调整副本数，二者均不提供有状态身份管理。
> - **脑裂防护的边界**：StatefulSet 提供稳定身份与有序启动以降低冲突风险，但完整的防脑裂仍需应用自身的一致性协议（如 Raft）或仲裁机制；Leader Election 是分布式系统中的选主模式，并非 StatefulSet 内建功能。

## 知识图谱关联
- **基础依赖**：[[PersistentVolume and PersistentVolumeClaim]] — 通过 `volumeClaimTemplates` 为每个有状态副本绑定独立 PVC/PV
- **基础依赖**：[[Headless Service]] — 配合 `serviceName` 为 StatefulSet Pod 提供稳定的 DNS 网络标识
- **相关概念**：[[Init Container]] — 可在挂载持久卷后主容器启动前执行数据或 schema 初始化
- **易混对比**：[[Deployment]] — 两者 Pod 模板结构相同，但 Deployment 面向无状态副本，不保证有序身份
- **易混对比**：[[Pod Disruption Budget (PDB)]] — PDB 只限制自愿中断数量，不负责有状态身份与存储管理

## 相关题目（共 5 题）
- [[04 - KCNA Practice Exam 4#Question 28|Exam 4 Q28]]：需要持久化存储和稳定网络标识的有状态负载最适用 StatefulSet
- [[05 - KCNA Practice Exam 5#Question 7|Exam 5 Q7]]：稳定唯一身份与有序部署有助于降低分布式有状态应用冲突（如 split-brain）风险
- [[05 - KCNA Practice Exam 5#Question 8|Exam 5 Q8]]：Deployment 与 StatefulSet 的容器规范结构相同，所有副本容器定义一致
- [[02 - KCNA Practice Exam 2#Question 21|Exam 2 Q21]]：数据库等有状态应用的场景最适合由 StatefulSet 管理
- [[02 - KCNA Practice Exam 2#Question 25|Exam 2 Q25]]：StatefulSet 的定义特征是稳定唯一身份及通过 `volumeClaimTemplates` 提供独立持久存储
