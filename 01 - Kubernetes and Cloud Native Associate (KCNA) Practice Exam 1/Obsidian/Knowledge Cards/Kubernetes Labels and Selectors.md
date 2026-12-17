---
title: "Kubernetes Labels and Selectors"
aliases:
  - "Kubernetes 标签（Labels）与选择器（Selectors）"
  - "Kubernetes Labels"
  - "Labels and Selectors"
  - "Label Selectors"
  - "标签选择器"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 7
---

# Kubernetes Labels and Selectors · Kubernetes 标签（Labels）与选择器（Selectors）

> [!abstract] 一句话定义
> Labels 是附加在 Kubernetes 对象上的键值对标识元数据，Selectors 是基于标签匹配和筛选对象子集的查询机制，二者共同支撑资源分组、服务发现与控制器关联。

## 核心要点
- **Labels（标识元数据）**：附加在 Pod、Service、Deployment、Node、Namespace 等对象上的 `key: value` 键值对，用于分类、组织和识别对象（如 `env: prod`、`team: payment`），支持按团队/项目/环境进行成本归集与分摊。
- **Selectors（筛选查询）**：基于标签匹配对象的表达式，支持等值选择（`app=web`、`tier!=frontend`）和集合选择（`env in (prod, staging)`），被 Service、Deployment、ReplicaSet、NetworkPolicy、kubectl 等广泛使用。
- **命令行过滤**：`kubectl get pods -l app=web` 中的 `-l`（`--selector`）只读取并过滤带有 `app=web` 标签的 Pod，不会创建或修改标签；变更标签使用 `kubectl label`。
- **与 Annotations 的分工**：Labels 用于标识和选择；Annotations 存储非标识性的任意元数据（如说明文字、外部链接、工具配置），控制平面不使用注解进行对象选择。
- **与 Namespaces 的分工**：Labels 提供细粒度的跨命名空间分组与选择；Namespaces 提供名称作用域和逻辑边界，但不控制 Pod 节点分布，也不直接提供安全隔离（需配合 RBAC/NetworkPolicy）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆 Labels 与 Selectors**：Labels 是对象上的元数据，Selectors 是筛选查询机制；只有标签而没有选择器，系统无法按条件筛选对象子集。
> - **适用范围误判**：Label 不只能打在 Node 上，Selector 也不限于 Service 或 Pod，更不是用来定义 NetworkPolicy 的（NetworkPolicy 用 Selector 选择目标 Pod）。
> - **查询与变更混淆**：`kubectl get pods -l app=web` 是只读查询，不是创建或编辑标签。
> - **与 Annotations/ConfigMap/Taints 混淆**：注解不承担标识分类，ConfigMap 存配置数据，节点亲和性与污点（Taints/Tolerations）定义在 `spec` 专用字段中而非注解中。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — 通过 `spec.selector` 匹配 Pod 标签并交由 ReplicaSet 维持副本
- **相关概念**：[[Kubernetes Annotations]] — 存储非标识性元数据，与 Labels 的标识筛选用途互补
- **相关概念**：[[Kubernetes Namespaces]] — 提供名称作用域与逻辑隔离边界，常与 Labels 配合使用
- **相关概念**：[[Node Selection and Node Affinity]] — 利用节点标签（`nodeSelector`/nodeAffinity）调度 Pod
- **易混对比**：[[Kubernetes NetworkPolicy]] — 使用 Pod Selector 选定受控 Pod，但 Labels 本身不定义网络策略

## 相关题目（共 7 题）
- [[05 - KCNA Practice Exam 5#Question 1|Exam 5 Q1]]：Labels 通过细粒度分类和组织资源有效支持成本归集与管理
- [[05 - KCNA Practice Exam 5#Question 31|Exam 5 Q31]]：`kubectl get pods -l app=web` 展示的是用选择器过滤已有 Pod 而非创建或修改标签
- [[03 - KCNA Practice Exam 3#Question 43|Exam 3 Q43]]：Labels 是对象上的标识键值对，Selectors 是基于标签匹配对象的查询机制
- [[02 - KCNA Practice Exam 2#Question 6|Exam 2 Q6]]：Labels 是对 Pod、Service 等资源进行分类和组织的基本方法
- [[02 - KCNA Practice Exam 2#Question 58|Exam 2 Q58]]：Namespaces 提供逻辑作用域边界，Labels 提供细粒度分组与选择，二者均不直接控制节点分布或安全隔离
- [[04 - KCNA Practice Exam 4#Question 38|Exam 4 Q38]]：Label Selectors 用于筛选并检索共享指定标签的资源集合
- [[04 - KCNA Practice Exam 4#Question 40|Exam 4 Q40]]：Annotations 用于存储非标识性工具元数据，Labels 用于标识与筛选
