---
title: "etcd"
aliases:
  - "etcd 分布式键值存储"
  - "etcd 分布式键值存储与高可用仲裁"
  - "etcd 键值存储与大小限制"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 4
---

# etcd · etcd 分布式键值存储

> [!abstract] 一句话定义
> `etcd` 是基于 Raft 一致性算法的分布式强一致性键值存储，作为 Kubernetes 集群所有状态与配置数据的“事实来源”（source of truth）。

## 核心要点
- **集群状态的事实来源**：保存 Pod 定义、Service 配置、持久卷（PV）等全部集群元数据，控制平面各组件均通过 API Server 依赖它读写状态，以维持集群状态的一致视图。
- **单一职责**：`etcd` 只负责数据存储与一致性维护，不直接提供 REST 请求处理、负载均衡、网络策略或容器调度执行能力。
- **Raft 共识与高可用仲裁（Quorum）**：基于 Raft 算法进行共识决策；高可用部署必须配置**奇数个成员节点**（最少 3 个，如 3、5），以便在节点故障或网络分区时仍维持多数派（`N/2 + 1`），防止脑裂（split-brain）。
- **跨可用区部署**：应将奇数个 `etcd` 成员分布在不同可用区，避免将成员集中在同一可用区形成单点故障，同时兼顾容错与仲裁能力。
- **约 1.5MB 大小限制的含义**：指的是**单个 value 的建议最大尺寸**（可通过 `--max-request-bytes` 调整），旨在防止大对象写入影响性能与稳定性，而不是整个数据库文件的总大小或所有 key 的总配额。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **把 API Server 当事实存储**：API Server 是无状态的 REST 入口，真正的数据持久化在 `etcd`。
> - **误读 1.5MB 限制**：它不是整个 `etcd` 数据库文件上限、单节点最佳容量或所有 key 的总存储配额。
> - **混淆 HA 仲裁与备份/网络优化**：跨可用区部署奇数节点是为了防止脑裂的 Raft 仲裁要求，而非每日云备份灾难恢复、网络隔离优化或单可用区低延迟。
> - **职责误判**：跨节点流量负载均衡由 `kube-proxy` 等网络机制负责，Pod 节点选择由 `kube-scheduler` 负责，容器运行由节点组件负责，均非 `etcd` 职责。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 所有对 etcd 的读写均经由 API Server 发起
- **相关概念**：[[Kubernetes Cluster Architecture]] — etcd 是控制平面的核心状态存储组件
- **相关概念**：[[Kubernetes Secrets]] — Secret 等敏感元数据同样编码存储在 etcd 中
- **易混对比**：[[kube-controller-manager]] — etcd 被动存储状态，控制器主动监听并调谐状态

## 相关题目（共 4 题）
- [[02 - KCNA Practice Exam 2#Question 35|Exam 2 Q35]]：1.5MB 限制指单个 value 的建议最大尺寸而非数据库总容量
- [[04 - KCNA Practice Exam 4#Question 17|Exam 4 Q17]]：`etcd` 是集群所有状态与配置数据的“事实来源”
- [[04 - KCNA Practice Exam 4#Question 21|Exam 4 Q21]]：高可用 `etcd` 初始部署时配置跨可用区奇数成员以维持仲裁、防止脑裂
- [[05 - KCNA Practice Exam 5#Question 38|Exam 5 Q38]]：`etcd` 用于保存集群配置和状态数据，不直接执行负载均衡或调度
