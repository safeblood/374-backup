---
title: "Flux and GitOps Toolkit"
aliases:
  - "Flux 与 GitOps Toolkit"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Flux and GitOps Toolkit · Flux 与 GitOps Toolkit

> [!abstract] 一句话定义
> Flux 是基于 GitOps Toolkit 构建的 CNCF GitOps 持续交付产品，而 GitOps Toolkit 提供可组合的 API 与专用控制器，用于构建 GitOps 系统及自定义集成。

## 核心要点
- Flux 以 Git 为期望状态来源，通过持续同步控制器让 Kubernetes 集群状态向仓库声明收敛。
- GitOps Toolkit 将源管理、调和、通知等能力拆分为可组合 API 和工具，便于扩展 GitOps 系统，而不只是一套固定的流水线。
- Flux 与 Argo CD 都能实践 GitOps，但产品架构、控制器实现和运维界面不同，不能把二者混为一谈。
- 选择 Flux 时关注的是它自身的持续交付与模块化生态，而非简单等同于 Helm 或通用 CI 工具。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Argo CD 同样是声明式 GitOps 工具，但不是用 GitOps Toolkit 构建的。
> - Jenkins X、Spinnaker 等偏流水线式 CI/CD，不属于本题所指的 GitOps Toolkit 产品。
> - GitOps Toolkit 是构建可组合 GitOps 系统的组件体系，不是某个云厂商的托管服务。

## 知识图谱关联
- **基础依赖**：[[GitOps]] — Flux 与 Toolkit 都围绕声明式状态和持续调和展开。
- **易混对比**：[[Argo CD ApplicationSet]] — 代表 Argo 生态的批量应用交付，与 Flux 产品体系不同。
- **易混对比**：[[Traditional CI-CD Pipeline]] — 传统流水线不必然提供 Git 状态持续调和。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 19|Exam 5 Q19]]：识别基于 GitOps Toolkit 构建的 Flux 产品。
