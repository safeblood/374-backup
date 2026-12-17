---
title: "Pod Health Probes"
aliases:
  - "容器健康检查探针（Probes）"
  - "Pod Health Probes"
  - "Container Health Probes"
  - "Readiness Probe"
  - "Container Probes Execution Order"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 3
---

# Pod Health Probes · 容器健康检查探针（Probes）

> [!abstract] 一句话定义
> Kubernetes 通过存活（Liveness）、就绪（Readiness）和启动（Startup）三种探针监控容器健康状态，分别负责故障重启、Service 流量接入控制与慢启动保护。

## 核心要点
- **Liveness Probe（存活探针）**：检测容器运行期间是否存活/响应，连续失败达到 `failureThreshold` 时按 `restartPolicy` 自动重启容器，用于从死锁或无响应状态中恢复。
- **Readiness Probe（就绪探针）**：周期性检测容器是否已准备好接收流量；失败时即使容器仍在运行，Pod 也会变为 `Not Ready`（如 `0/1`），并被排除出 Service 的可用端点（Endpoints/EndpointSlice），**不会重启容器**。
- **Startup Probe（启动探针）**：仅在容器启动初始化阶段检测应用是否启动完成；慢启动应用必须等 Startup Probe 成功后才算通过初始化阶段。
- **标准执行顺序**：若配置了 `startupProbe`，它**最先执行且必须成功**；成功之后，`readinessProbe` 与 `livenessProbe` 才会在容器整个生命周期内**并发（concurrently）独立执行**。若未配置 `startupProbe`，Readiness 和 Liveness 探针将立即开始执行。

| 探针 | 失败动作 | 主要目的 |
| --- | --- | --- |
| `startupProbe` | 在启动期内反复探测，超时则重启容器 | 防止慢启动应用被存活探针误杀 |
| `readinessProbe` | 从 Service 端点摘除，不重启容器 | 确保未就绪实例不接收流量 |
| `livenessProbe` | 按 `restartPolicy` 重启容器 | 自动恢复死锁或无响应容器 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆就绪与存活探针**：Readiness 失败只切流量不重启容器；需要运行期无响应时自动重启容器的是 `livenessProbe`。
> - **混淆探针执行顺序**：不是 Liveness 先于 Startup，也不是三种探针同时启动；正确顺序是 `Startup` 先成功，随后 `Readiness` 与 `Liveness` 并发运行。
> - **资源对象误判**：`resourceQuota`（ResourceQuota）是命名空间资源配额限制，不是健康检查机制。
> - **与其他机制混淆**：PDB 限制自愿中断，不控制基于就绪状态的流量路由；Topology Spread Constraints 影响跨故障域调度；StorageClass Provisioner 负责动态存储供应，均与就绪探针无关。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — 探针由节点上的 kubelet 周期性执行并执行重启或更新 Ready 条件
- **相关概念**：[[Kubernetes Pod]] — 探针结果直接影响 Pod 的 Ready 状态与容器重启行为
- **相关概念**：[[Endpoints and EndpointSlice]] — Readiness Probe 失败时从 Service 端点列表中摘除该 Pod IP
- **易混对比**：[[Pod Failure Troubleshooting]] — CrashLoopBackOff 可能由启动异常或 Liveness Probe 持续失败触发

## 相关题目（共 3 题）
- [[03 - KCNA Practice Exam 3#Question 60|Exam 3 Q60]]：`livenessProbe` 在容器运行期间无响应时按重启策略自动重启容器
- [[04 - KCNA Practice Exam 4#Question 63|Exam 4 Q63]]：探针执行顺序为 Startup Probe 先成功，随后 Readiness 与 Liveness Probe 并发独立执行
- [[05 - KCNA Practice Exam 5#Question 46|Exam 5 Q46]]：Readiness Probe 失败使 Pod 处于非就绪状态（0/1）并被排除出 Service 可用端点以阻止流量进入
