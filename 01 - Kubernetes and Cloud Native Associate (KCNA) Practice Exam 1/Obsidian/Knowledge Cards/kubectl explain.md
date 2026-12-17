---
title: "kubectl explain"
aliases:
  - "kubectl explain 资源字段文档查询"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 1
---

# kubectl explain · kubectl explain 资源字段文档查询

> [!abstract] 一句话定义
> `kubectl explain` 显示 Kubernetes 资源及其字段的官方文档与定义，帮助用户在编写 YAML 清单时快速确认字段类型、必填项和默认值。

## 核心要点
- **主要作用**：显示 Kubernetes 资源及其字段的官方文档和字段定义（documentation and field definitions）。
- **递归查询嵌套字段**：如 `kubectl explain pod.spec.containers`、`kubectl explain deployment.spec.strategy --recursive`，便于确认字段层级、类型和默认值。
- **不查运行实例**：它不查询集群中具体运行实例的实时状态，也不用于读取日志或在容器内执行命令。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **explain ≠ describe**：`kubectl describe` 查看具体 Pod/Deployment 实例的详细状态与事件，`kubectl explain` 查看资源字段定义文档。
> - **不替代日志与 exec**：读取日志用 `kubectl logs`，在容器内执行命令用 `kubectl exec`。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — explain 展示的就是 Kubernetes API 资源 Schema 定义
- **相关概念**：[[CustomResourceDefinition (CRD)]] — 安装 CRD 后同样可用 explain 查询自定义资源字段
- **易混对比**：[[kubectl Basics and Inspection]] — `kubectl describe` 查看运行实例状态，`explain` 查看字段定义文档

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 29|Exam 4 Q29]]：`kubectl explain` 的主要目的是显示 Kubernetes 资源及其字段的官方文档与字段定义。
