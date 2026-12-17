---
title: "Deployment"
aliases:
  - "Deployment 与 ReplicaSet"
  - "Deployment"
  - "Kubernetes Deployment"
  - "Deployment 工作负载"
  - "Deployment and ReplicaSet Relationship"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 5
---

# Deployment · Deployment 与 ReplicaSet

> [!abstract] 一句话定义
> Deployment 是管理无状态应用的声明式控制器，通过自动创建并管理底层 ReplicaSet 来维持期望副本数，并提供滚动更新、扩缩容与回滚能力。

## 核心要点
- **Deployment 与 ReplicaSet 的层级关系**：Deployment 处于更高抽象层，创建时由控制器自动生成底层 `ReplicaSet`；每次更新 Pod 模板通常会生成对应新版本 ReplicaSet（旧版本保留用于回滚）。
- **职责分工**：`ReplicaSet` 只负责通过标签选择器维持指定数量的 Pod 副本（`spec.replicas`），而 `Deployment` 负责版本滚动发布与更新策略。
- **关键 YAML 字段**：Pod 模板定义在 `spec.template`，容器列表位于 `spec.template.spec.containers`；副本数由 `spec.replicas` 指定，Pod 匹配规则由 `spec.selector` 指定。
- **副本数独立于节点数**：例如 20 节点集群中运行恰好 5 个无状态前端实例并支持滚动更新，应使用 `replicas: 5` 的 Deployment，副本数不随节点数变化。
- **常用操作命令**：`kubectl scale deployment <name> --replicas=N` 扩缩容，`kubectl set image deployment/<name> <container>=<image>` 更新镜像。

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 5
  selector:
    matchLabels:
      app: web
  template:              # 定义 Pod 模板
    metadata:
      labels:
        app: web
    spec:
      containers:
        - name: nginx
          image: nginx:1.25
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **层级关系误解**：误以为 Deployment 是 ReplicaSet 的一种类型、两者完全无关或继承关系，或误以为 ReplicaSet 用于给 Deployment 提供持久化存储。
> - **与 StatefulSet 混淆**：StatefulSet 面向需要稳定身份与持久存储的有状态应用；无状态 Web 应用用 Deployment 更简单高效。
> - **与 ReplicaSet 混用**：只要求维持副本数可以用 ReplicaSet，但它不包含 Deployment 的完整声明式更新与回滚能力。
> - **与 DaemonSet/Job/Service/PV 混淆**：DaemonSet 每节点运行一个实例（数量随节点变化）；Job/CronJob 面向一次性/定时批任务；Service 提供网络访问而非部署管理；PV 是存储资源；裸 Pod 缺乏副本管理与滚动更新能力。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Deployment 通过 `spec.template` 描述并创建 Pod
- **相关概念**：[[Rolling Update and Rollback]] — Deployment 的默认更新策略与版本回滚机制
- **相关概念**：[[Kubernetes Workload Controllers]] — 无状态工作负载在各类控制器中的选型
- **相关概念**：[[Kubernetes Labels and Selectors]] — Deployment 通过 selector 关联并管理其 ReplicaSet 与 Pod
- **易混对比**：[[StatefulSet]] 与 [[DaemonSet]] — 分别面向有状态实例和每节点单实例，区别于 Deployment 的任意副本数管理

## 相关题目（共 5 题）
- [[01 - KCNA Practice Exam 1#Question 55|Exam 1 Q55]]：20 节点集群运行固定 5 个无状态前端实例并支持滚动更新应使用 Deployment
- [[05 - KCNA Practice Exam 5#Question 3|Exam 5 Q3]]：部署无状态应用最合适的对象是 Deployment
- [[05 - KCNA Practice Exam 5#Question 37|Exam 5 Q37]]：需要零停机更新与自动回滚能力的可扩展 Web 应用适合 Deployment
- [[05 - KCNA Practice Exam 5#Question 54|Exam 5 Q54]]：Deployment 中定义 Pod 模板的字段是 `spec.template`
- [[04 - KCNA Practice Exam 4#Question 51|Exam 4 Q51]]：Deployment 自动创建并管理底层 ReplicaSet，负责版本更新而 ReplicaSet 维持副本数
