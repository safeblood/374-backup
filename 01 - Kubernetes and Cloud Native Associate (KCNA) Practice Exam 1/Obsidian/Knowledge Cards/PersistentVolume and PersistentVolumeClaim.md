---
title: "PersistentVolume and PersistentVolumeClaim"
aliases:
  - "持久卷（PV）与持久卷声明（PVC）"
  - "Persistent Storage (PV, PVC, StorageClass)"
  - "持久化存储与 PVC"
  - "Persistent Volumes (PV)"
  - "持久卷（PersistentVolume）"
  - "PersistentVolume Reclamation and PVC Sharing"
  - "PV 回收策略与 PVC 数据共享"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/storage
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Storage"
question_count: 4
---

# PersistentVolume and PersistentVolumeClaim · 持久卷（PV）与持久卷声明（PVC）

> [!abstract] 一句话定义
> PersistentVolume（PV）代表集群中独立于 Pod 生命周期的持久存储资源，PersistentVolumeClaim（PVC）是 Pod 对存储的请求，二者绑定实现数据持久化与共享。

## 核心要点
- **持久化挂载方式**：为 Pod 添加持久化存储的标准方式是在 Pod `spec` 中引用 PersistentVolumeClaim（PVC）并挂载到容器；PVC 由集群中的 PersistentVolume（PV）满足，适用于数据库等跨重启保存数据的场景。
- **StorageClass 定位**：StorageClass 定义存储类别，由 PVC 引用以动态供给 PV，不能直接挂载到 Pod。
- **PV 回收策略（`persistentVolumeReclaimPolicy`）**：
  - `Retain`：手动回收策略。PVC 删除后 PV 保留，由管理员决定后续处理。
  - `Delete`：自动回收策略。PVC 删除时自动删除 PV。
  - `Recycle`：早期用于简单擦除数据的策略，现已废弃并从新版 Kubernetes 中移除。
- **跨 CronJob 数据共享**：让不同时间运行的多个 CronJob 挂载同一个 PVC（需存储后端支持相应访问模式，如 RWX），即可实现跨任务读写同一持久卷。

| 回收策略 | 行为 | 状态 |
| --- | --- | --- |
| `Retain` | PVC 删除后保留 PV，手动回收 | 手动回收策略 |
| `Delete` | PVC 删除时自动删除 PV | 自动回收策略 |
| `Recycle` | 简单擦除数据后复用 | 已废弃并移除 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **StorageClass 不能直接挂 Pod**：它只供 PVC 引用以动态供给存储；ConfigMap 仅提供配置数据，DaemonSet 用于每节点运行 Pod。
> - **Recycle 不是手动回收**：手动回收对应 `Retain`；`Reclaim` 和 `Release` 并非合法的 `reclaimPolicy` 取值。
> - **共享大文件不用 ConfigMap/Secret**：跨 CronJob 共享业务数据用同一 PVC；ConfigMap/Secret 不适合大文件共享，Job Controller 只管理生命周期不提供存储。

## 知识图谱关联
- **基础依赖**：[[Container Storage Interface (CSI)]] — CSI 驱动负责将底层存储动态供给为 PV
- **相关概念**：[[CronJob and Job]] — 多个 CronJob 可挂载同一 PVC 实现跨任务数据共享
- **易混对比**：[[Ephemeral Storage]] — Ephemeral Storage 随 Pod 删除，PV/PVC 独立保留数据

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 15|Exam 1 Q15]]：为 Pod 添加持久化存储的标准方式是在 Pod spec 中定义并挂载 PersistentVolumeClaim（PVC）。
- [[03 - KCNA Practice Exam 3#Question 15|Exam 3 Q15]]：手动回收策略（Manual Reclamation Policy）通常指 `Retain`，PVC 删除后保留 PV 由管理员处理。
- [[03 - KCNA Practice Exam 3#Question 64|Exam 3 Q64]]：让不同时间运行的多个 CronJob 挂载同一个 PVC 可实现跨任务持久数据共享。
- [[04 - KCNA Practice Exam 4#Question 24|Exam 4 Q24]]：管理和提供独立于 Pod 生命周期的持久化数据应使用 PersistentVolume（配合 PVC 使用）。
