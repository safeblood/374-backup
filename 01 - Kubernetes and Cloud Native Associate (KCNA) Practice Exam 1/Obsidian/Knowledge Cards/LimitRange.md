---
title: "LimitRange"
aliases:
  - "LimitRange 资源限制范围"
  - "LimitRange"
  - "资源限制范围（LimitRange）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 1
---

# LimitRange · LimitRange 资源限制范围

> [!abstract] 一句话定义
> LimitRange 用于在命名空间内为 Pod 和容器设置默认的 requests/limits（`default`、`defaultRequest`）以及最小/最大资源约束（`min`、`max`）。

## 核心要点
- **单对象粒度约束**：作用于命名空间内的单个 Pod 或容器，可设置默认资源请求与限制、最小值和最大值，避免单个 Pod 无限制占用资源或配置过小导致调度失败。
- **关键字段**：`default`（默认 limits）、`defaultRequest`（默认 requests）、`min`、`max`，均定义在 `spec.limits` 列表中，按 `type: Container` 或 `type: Pod` 生效。
- **无 LimitRange 时的行为**：Pod 显式指定 `resources.limits` 时，即使没有 LimitRange 也会原样生效，不会被拒绝或忽略；Kubernetes 也不会自动创建 LimitRange。
- **与 ResourceQuota 配合**：LimitRange 管单 Pod/容器边界，ResourceQuota 管命名空间聚合总量，两者常结合使用。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **误以为无 LimitRange 会拒绝 Pod**：显式设置了 `resources.limits` 的 Pod 在没有 LimitRange 的命名空间中仍会正常被接受并按配置生效。
> - **误以为会静默忽略 limits 或自动创建**：K8s 不会静默忽略用户显式指定的 limits，也不会自动为命名空间创建默认 LimitRange。
> - **与 ResourceQuota 混淆**：LimitRange 不限制命名空间内所有 Pod 的累计资源总量，聚合上限属于 ResourceQuota。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Namespaces]] — LimitRange 定义在特定命名空间内生效
- **易混对比**：[[ResourceQuota]] — ResourceQuota 限制命名空间聚合总量，LimitRange 限制单个 Pod/容器
- **相关概念**：[[Kubernetes Pod]] — LimitRange 为 Pod/容器的 `resources` 字段提供默认值与边界校验

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 43|Exam 2 Q43]]：命名空间无 LimitRange 时，Pod 显式设置的 `resources.limits` 仍会正常生效
