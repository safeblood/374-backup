---
title: "Kustomize"
aliases:
  - "Kustomize"
  - "Kustomize 多环境配置管理"
  - "Helm vs Kustomize"
  - "Helm 与 Kustomize 多环境配置"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Kustomize · Kustomize 多环境配置管理

> [!abstract] 一句话定义
> Kustomize 通过 base、overlays 和 patches 在不修改公共基础清单的情况下叠加环境特定变更，是 Kubernetes 原生的无模板配置定制工具。

## 核心要点
- `base` 保存可复用的基础资源清单，`overlays` 为开发、预生产和生产等环境引用 base 并叠加差异。
- 可通过 patches、资源替换、公共标签/注解和名称前缀等定制最终清单，通常以 JSON Patch 或战略合并补丁表达增量修改。
- 渲染结果可使用 `kubectl kustomize` 预览，或通过 `kubectl apply -k` 直接应用，便于评审和保持声明式工作流。
- 与 Helm 相比，Kustomize 不依赖 Go templates 和 values 参数替换；它通过“公共 base + 环境 overlay”组织差异。
- 两者都原生支持多环境部署，选型重点是无模板补丁机制还是可复用 Chart 的参数化包管理。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要颠倒机制：Helm 主要用 values 参数化模板，Kustomize 主要用 overlays 和 patches，而非手动给 Helm 打补丁。
> - Kustomize 的 overlay 需要显式定义，并非自动发现环境；base 被复用时也不应直接为每个环境复制修改。
> - Kustomize 与 Helm 都能渲染多环境清单，但 Kustomize 不是 Chart 包管理器。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — overlays 最终组合并定制标准 YAML 清单。
- **相关概念**：[[Helm]] — 以 values 和 Go templates 实现另一种多环境配置方式。
- **相关概念**：[[GitOps]] — base/overlay 可纳入 Git，由同步工具持续应用。
- **易混对比**：[[Argo CD ApplicationSet]] — ApplicationSet 负责批量生成应用，Kustomize 负责单份清单的环境定制。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 56|Exam 1 Q56]]：区分 Helm 的 values 模板替换与 Kustomize 的 overlay/补丁机制。
