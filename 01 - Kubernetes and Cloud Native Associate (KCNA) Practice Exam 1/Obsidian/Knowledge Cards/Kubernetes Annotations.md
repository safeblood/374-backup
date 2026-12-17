---
title: "Kubernetes Annotations"
aliases:
  - "Kubernetes 注解（Annotations）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 1
---

# Kubernetes Annotations · Kubernetes 注解（Annotations）

> [!abstract] 一句话定义
> Annotations 是 Kubernetes 对象上用于存储非标识性键值元数据的机制，供外部工具或系统读取，不参与核心资源的分组与选择器匹配。

## 核心要点
- **非标识性元数据**：Annotations 专用于存储非标识性（non-identifying）key/value 元数据，如构建版本、部署信息或工具配置说明，值长度和格式比 Labels 更宽松。
- **与 Labels 的分工**：Labels 用于标识对象并支持选择器分组（如 Service 选 Pod、nodeSelector 选节点）；Annotations 供外部工具读取，不参与核心分组选择。
- **配置归属独立字段**：HPA 自定义指标、NetworkPolicy 规则和节点亲和性均通过各自独立的 API 字段配置，而不是依赖 Annotations。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Annotations ≠ Labels**：Labels 负责标识和选择器匹配，Annotations 只存非标识性元数据。
> - **功能配置不靠注解**：HPA 指标通过 `metrics` 字段与 Custom Metrics API 配置，NetworkPolicy 通过策略规则配置，节点亲和性通过 `spec.affinity` 配置，都不能当作元数据存储功能。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Labels and Selectors]] — Labels 与 Annotations 同属对象元数据，但只有 Labels 参与选择器匹配
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 的扩缩容指标通过 metrics 字段而非 annotations 配置
- **易混对比**：[[Node Selection and Node Affinity]] — 节点选择依赖节点 Labels 和 affinity 字段，而非 annotations

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 10|Exam 2 Q10]]：专用于存储非标识性元数据供外部工具读取的 Kubernetes 特性是 Annotations。
