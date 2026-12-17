---
title: "Immutable ConfigMaps and Secrets"
aliases:
  - "不可变 ConfigMap 与 Secret"
  - "Immutable ConfigMaps and Secrets"
  - "不可变 ConfigMap 与 Secret（immutable: true）"
  - "Immutable Secrets"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 1
---

# Immutable ConfigMaps and Secrets · 不可变 ConfigMap 与 Secret

> [!abstract] 一句话定义
> ConfigMap 和 Secret 支持将顶层 `immutable` 属性设置为 `true`，使数据在创建后无法被修改，从而防止运行中的应用因配置被意外更新而受到影响。

## 核心要点
- **顶层 `immutable: true`**：在 ConfigMap 或 Secret 清单中设置 `immutable: true` 后，对象数据即被锁定，确保创建后不可更改。
- **更新报错保护**：一旦设为不可变，任何尝试更新该对象的 `data` 或 `stringData` 的请求都会返回 API 错误，防止误修改影响运行中的应用。
- **适用范围限定**：Pods、Deployments、Services、Ingresses、StatefulSets 和 DaemonSets 均不提供这种顶层的 `immutable: true` 属性。
- **特定字段天然不可变 vs 整体不可变**：Service 的 `clusterIP` 等个别字段在创建后本身具有不可变性，但并非通过 `immutable: true` 属性实现；若需更新不可变 ConfigMap/Secret 的内容，只能新建对象并切换引用。

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
immutable: true
data:
  config.yaml: |
    feature_flag: enabled
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **扩大 immutable 属性适用范围**：误以为 Pods/Deployments、Services/Ingresses 或 StatefulSets/DaemonSets 也支持通过 `immutable: true` 锁定全部数据。
> - **混淆字段不可变与对象不可变**：把 Service `clusterIP` 等特定字段天然不可变，与 ConfigMap/Secret 专用的顶层 `immutable: true` 属性混为一谈。

## 知识图谱关联
- **基础依赖**：[[ConfigMap]] — 配置字典对象，支持 `immutable: true` 锁定键值数据
- **基础依赖**：[[Kubernetes Secrets]] — 敏感信息对象，同样支持 `immutable: true` 锁定敏感数据
- **相关概念**：[[Kubernetes REST API and Manifests]] — 不可变对象在 API 更新校验时拒绝 `data` 变更
- **相关概念**：[[Deployment]] — 通常通过引用新的 ConfigMap/Secret 名称触发滚动更新以替代原地修改不可变配置

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 62|Exam 4 Q62]]：ConfigMap 和 Secret 可使用顶层 `immutable: true` 属性确保创建后数据不可被修改
