---
title: "Kubernetes Workload Controllers"
aliases:
  - "Kubernetes 工作负载控制器概览"
  - "Kubernetes Workload Controllers"
  - "Kubernetes 工作负载控制器"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 2
---

# Kubernetes Workload Controllers · Kubernetes 工作负载控制器概览

> [!abstract] 一句话定义
> Kubernetes 提供 Deployment、StatefulSet、DaemonSet 和 Job/CronJob 等工作负载控制器，分别针对无状态服务、有状态应用、节点级守护进程和批处理任务维持期望运行状态。

## 核心要点
- **Deployment**：用于管理无状态应用，通过底层 ReplicaSet 维持指定副本数，内置声明式扩缩容、滚动更新（RollingUpdate）与回滚（rollback）能力。
- **StatefulSet**：用于有状态应用（如数据库、消息队列），提供稳定的网络标识（有序 Pod 名与主机名）、`volumeClaimTemplates` 持久化存储以及有序的部署、扩缩容和终止。
- **DaemonSet**：确保每个（或匹配 `nodeSelector`/亲和性规则的选定）节点上运行一个 Pod 副本，节点增减时自动创建或清理，常用于日志采集器、监控代理与网络插件。
- **CronJob 与 Job**：CronJob 使用类 Linux crontab 的 cron 表达式按周期创建 Job，Job 控制器再创建运行至完成的 Pod，适用于定时离线批处理任务。
- **裸 Pod vs 控制器**：直接创建的 Pod 没有副本维持、自愈和滚动更新能力，生产环境应通过合适的工作负载控制器管理。

| 需求场景 | 推荐控制器 |
| --- | --- |
| 多副本无状态 Web 应用、零停机滚动更新与回滚 | `Deployment` |
| 数据库、消息队列等需稳定身份与独立持久卷 | `StatefulSet` |
| 每个节点运行日志采集/监控/安全代理 | `DaemonSet` |
| 每小时/每天定时运行的离线批处理任务 | `CronJob`（底层创建 `Job`） |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **用 Deployment 跑定时批处理**：Deployment 维持常驻副本，不提供 cron 定时调度；周期性批处理应使用 `CronJob`。
> - **用 StatefulSet 跑无状态 Web 服务**：徒增有序启动与存储绑定复杂度，无状态应用应优先使用 `Deployment`。
> - **用 DaemonSet 替代可控副本数应用**：DaemonSet 副本数由节点数决定，无法像 Deployment 那样自由指定任意业务副本数。
> - **运行一次即结束的批任务误用常驻控制器**：Job/CronJob 运行至完成即结束，而非长期驻留。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — 所有工作负载控制器最终都通过管理 Pod 模板来落地应用实例
- **相关概念**：[[Deployment]] — 无状态应用与滚动更新最常用的控制器
- **相关概念**：[[StatefulSet]] — 提供稳定身份与持久卷的有状态控制器
- **相关概念**：[[DaemonSet]] — 保证每个节点运行一个守护 Pod 的控制器
- **相关概念**：[[CronJob and Job]] — 负责定时与一次性批处理任务的控制器

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 7|Exam 3 Q7]]：按周期多次运行的批处理任务推荐使用 `CronJob`
- [[03 - KCNA Practice Exam 3#Question 21|Exam 3 Q21]]：需要多副本、滚动更新和便捷回滚的无状态 Web 应用应使用 `Deployment`
