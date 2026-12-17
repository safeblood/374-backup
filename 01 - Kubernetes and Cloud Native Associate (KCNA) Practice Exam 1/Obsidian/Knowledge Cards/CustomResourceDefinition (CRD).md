---
title: "CustomResourceDefinition (CRD)"
aliases:
  - "自定义资源定义（CRD）与 API 扩展"
  - "CustomResourceDefinition (CRD)"
  - "CRD"
  - "Custom Resource Definition"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 1
---

# CustomResourceDefinition (CRD) · 自定义资源定义（CRD）与 API 扩展

> [!abstract] 一句话定义
> CustomResourceDefinition（CRD）允许开发者在 Kubernetes 主 API 中注册自定义资源类型，使自定义对象能够像内置 Pod、Service 一样通过 `kubectl` 和 API Server 进行声明式管理。

## 核心要点
- **扩展 Kubernetes API**：通过 `apiextensions.k8s.io/v1` 的 `CustomResourceDefinition` 声明自定义资源（如 `Application`、`Database`、`Prometheus`），无需修改 Kubernetes 源码即可扩展 API。
- **声明式与自动化结合**：CRD 常与自定义 Controller / Operator 配合，由控制器监听自定义资源实例并执行调谐逻辑（如 Argo CD 的 `Application`、cert-manager 的 `Certificate`）。
- **使用方式**：创建 CRD 后，即可使用 `kubectl apply -f custom-resource.yaml` 创建自定义资源实例（Custom Resource, CR），并通过 `kubectl get <plural-name>` 查看。
- **另一种扩展机制——API 聚合层**：`API Aggregation Layer` 用于将多个独立的 API Server 聚合呈现为单一 API Server 入口（如 `metrics-server`、`prometheus-adapter`），与 CRD 机制不同。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆 CRD 与 API Aggregation Layer**：CRD 直接在主 API Server 中注册新资源类型（依赖 kube-apiserver 的 CRD 存储与校验）；API 聚合层通过 `APIService` 对象代理到独立的 API Server，适用于需要自定义鉴权/存储或高性能独立服务的场景。
> - **臆造术语**：`ExtendedAPIResource` 和 `Kubernetes Resource Extension (KRE)` 均不是 Kubernetes 中存在的 API 扩展机制或术语。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — CRD 由主 API Server 承载并提供 RESTful 端点
- **相关概念**：[[Metrics Server (metrics.k8s.io)]] — 通过 API Aggregation Layer 扩展指标 API 的典型例子
- **相关概念**：[[GitOps]] — Argo CD/Flux 大量依赖 CRD 定义声明式交付对象
- **易混对比**：[[Kubernetes REST API and Manifests]] — 内置 API 资源与 CRD 自定义资源在对象模型与成熟度上的关系

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 48|Exam 3 Q48]]：`CustomResourceDefinition (CRD)` 允许开发者定义和使用自己的资源类型以扩展 Kubernetes API
