---
title: "Kubernetes Pod"
aliases:
  - "Kubernetes Pod"
  - "Kubernetes Pods"
  - "Kubernetes Pod 基础与重启策略"
  - "Kubernetes Restart Policy"
  - "Pod Lifecycle Phases"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 7
---

# Kubernetes Pod · Kubernetes Pod

> [!abstract] 一句话定义
> Pod 是 Kubernetes 中最小、最基本的可部署与可执行计算单元，将一组紧耦合的一个或多个容器及其共享的网络和存储资源封装为一个应用运行实例。

## 核心要点
- **共享网络与存储**：同一 Pod 内的所有容器共享同一个 IP 地址、网络命名空间（可通过 `localhost` 通信）和存储卷（如临时存储 `emptyDir`）；集群在 Pod 层面分配 IP，而非给每个容器单独分配 Service 使用的 IP。
- **调度单位**：`kube-scheduler` 以 Pod 为单位选择节点，同一 Pod 内的所有容器必然共同调度到同一个节点上。
- **不支持直接扩缩容**：Pod 规格中**没有 `replicas` 字段**，副本数与扩缩容必须由 `Deployment`、`ReplicaSet` 或 `StatefulSet` 等上层控制器管理。
- **合法重启策略（`spec.restartPolicy`）**：仅有 `Always`（默认，容器退出即重启）、`OnFailure`（仅非零退出码时重启）和 `Never`（从不重启）。
- **合法生命周期阶段（`status.phase`）**：`Pending`（已接受但至少一个容器仍在等待资源分配或拉取镜像）、`Running`（已绑定节点且所有容器均已启动并运行）、`Succeeded`（也称 Completed，所有容器成功执行完毕）、`Failed`、`Unknown`。

```yaml
spec:
  restartPolicy: Always   # 可选值：Always（默认）、OnFailure、Never
  containers:
    - name: app
      image: nginx:1.25
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **层级混淆**：Deployment、ReplicaSet、StatefulSet 是更高层的 Pod 管理控制器；Node 是承载 Pod 的机器；Service 只提供网络身份与负载均衡；ConfigMap、PV 不能代替 Pod 的封装作用。
> - **Pod 扩缩容误区**：不能在 Pod spec 中设置 `replicas` 实现扩缩容；直接创建的裸 Pod 在节点故障时也不会被自动重建。
> - **虚构重启策略**：`Occasionally`、`Once`、`Frequently`、`Sometimes`、`OnDemand` 均非法，合法值只有 `Always`、`OnFailure`、`Never`。
> - **虚构阶段名**：`Initializing` 不是合法的 Pod phase；它对应的是 `initContainers` 初始化容器资源（或容器状态原因），拉取镜像期间的 Pod phase 是 `Pending` 而非 `Running`。

## 知识图谱关联
- **基础依赖**：[[Linux cgroups vs Namespaces]] — 同一 Pod 内容器共享 Linux 网络命名空间等内核隔离资源
- **相关概念**：[[Deployment]] — 管理无状态 Pod 副本、扩缩容与滚动更新的上层控制器
- **相关概念**：[[Init Container]] — 在主应用容器启动前按顺序执行初始化任务的 Pod 内组件
- **相关概念**：[[Pod Health Probes]] — 用于监控 Pod 内主容器健康状态并控制重启与流量接入
- **易混对比**：[[Kubernetes Service]] — Service 为 Pod 集合提供稳定网络入口，而 Pod 是实际运行实例的载体

## 相关题目（共 7 题）
- [[05 - KCNA Practice Exam 5#Question 6|Exam 5 Q6]]：将容器与共享存储、网络设置捆绑为单一可部署实例的资源是 Pod
- [[05 - KCNA Practice Exam 5#Question 21|Exam 5 Q21]]：调度器分配到节点的最小工作单位是由一个或多个紧耦合容器组成的 Pod
- [[05 - KCNA Practice Exam 5#Question 50|Exam 5 Q50]]：Pod 是 Kubernetes 中可定义和管理的最小计算单元
- [[02 - KCNA Practice Exam 2#Question 45|Exam 2 Q45]]：不能在 Pod spec 中直接设置 `replicas` 进行扩缩容
- [[02 - KCNA Practice Exam 2#Question 47|Exam 2 Q47]]：合法重启策略组合为 `Always`、`OnFailure`、`Never`
- [[01 - KCNA Practice Exam 1#Question 7|Exam 1 Q7]]：正在下载容器镜像时 Pod 通常处于 `Pending` 阶段
- [[05 - KCNA Practice Exam 5#Question 48|Exam 5 Q48]]：合法重启策略只有 `Always`、`Never`、`OnFailure`
