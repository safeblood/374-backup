---
title: "Ephemeral Storage"
aliases:
  - "临时存储（Ephemeral Storage）"
  - "临时存储 Ephemeral Storage"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/storage
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Storage"
question_count: 2
---

# Ephemeral Storage · 临时存储（Ephemeral Storage）

> [!abstract] 一句话定义
> Ephemeral Storage 是与 Pod 生命周期绑定的临时存储，由 Kubernetes 自动管理，适用于缓存、scratch 空间和可重建的临时文件，Pod 删除时数据随之删除。

## 核心要点
- **生命周期绑定 Pod**：Ephemeral Storage 是分配给 Pod 的临时存储，生命周期与 Pod 绑定，当 Pod 被删除时数据随之删除。
- **典型用途**：存储可轻易重建的临时文件、缓存数据或 scratch 空间，不适合保存关键持久数据。
- **自动管理与独立性**：由 Kubernetes 自动管理而非用户手动维护；每个 Pod 拥有独立的临时存储，同一节点上的多个 Pod 不会因此自动共享底层专属物理盘。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **持久存储 ≠ 临时存储**：跨 Pod 重启和删除仍保留数据、长期保存数据属于 Persistent Storage 范畴。
> - **NAS ≠ 临时存储**：多节点共享的网络附加存储（NAS）用于共享持久数据。
> - **节点物理盘 ≠ 自动共享**：节点专属物理盘不是临时存储的定义，同一节点多个 Pod 也不会自动共享底层专属物理盘。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Ephemeral Storage 的生命周期跟随 Pod
- **相关概念**：[[PersistentVolume and PersistentVolumeClaim]] — 需要跨重启和跨任务保留数据时应改用 PV/PVC
- **易混对比**：[[ConfigMap]] — ConfigMap 存非敏感配置键值对，临时存储存运行期临时文件与缓存

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 13|Exam 1 Q13]]：Ephemeral Storage 是与 Pod 生命周期绑定、Pod 重启或终止时被删除的自动管理临时存储。
- [[03 - KCNA Practice Exam 3#Question 11|Exam 3 Q11]]：Ephemeral Storage 是分配给 Pod、生命周期随 Pod 删除而结束的临时存储，适用于缓存与临时文件。
