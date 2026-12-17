---
title: "Kubernetes Garbage Collection"
aliases:
  - "Kubernetes 垃圾回收"
  - "Kubernetes Garbage Collection"
  - "GC"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 1
---

# Kubernetes Garbage Collection · Kubernetes 垃圾回收

> [!abstract] 一句话定义
> Kubernetes 垃圾回收器（Garbage Collector）自动清理不再被引用的无效集群资源，如孤立的 ReplicaSets、已终止的 Pods 和已完成的 Jobs，保持集群元数据整洁。

## 核心要点
- **自动清理无效资源**：垃圾回收器会自动清理孤立的 ReplicaSets（orphaned ReplicaSets，如超出 `revisionHistoryLimit` 的旧版本或所属 Deployment 已删除且无活跃副本管理的 RS）、已终止的 Pods 以及已完成的 Jobs（如配置了 `ttlSecondsAfterFinished` 的 Job）。
- **基于 OwnerReference 的级联回收**：当删除带有级联策略的父对象（如删除 Deployment）时，控制器会依据 `ownerReferences` 清理其子对象（ReplicaSet、Pod），避免孤儿资源持续累积。
- **常见清理范围**：已终止的 Pod（`--pod-gc-threshold` 控制保留数量，避免大量 Completed/Failed Pod 拖慢 API Server 与控制器）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **仍在使用的活跃资源不会被回收**：活跃的 ReplicaSets/Pods、ServiceAccounts、已绑定的 PersistentVolumes（PV）、当前 Deployment、HPA、Ingress、CronJob 和活跃 Service 均在使用中，不会被垃圾回收器清理。
> - **与正常扩缩容/存储回收策略区分**：垃圾回收针对的是“不再有用或失去所有者”的元数据对象，而不是直接删除正在提供服务的实例或随意清空仍被 PVC 引用的 PV。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — Deployment 删除或滚动更新后产生的旧 ReplicaSet 与终止 Pod 依赖垃圾回收清理
- **相关概念**：[[CronJob and Job]] — 已完成 Job 及其 Pod 是垃圾回收与 TTL 清理的重要对象
- **相关概念**：[[kube-controller-manager]] — 垃圾回收控制器与 TTL-after-finished 控制器均运行于控制平面

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 48|Exam 1 Q48]]：Kubernetes 垃圾回收器自动清理孤立的 ReplicaSets、已终止的 Pods 等不再使用的资源
