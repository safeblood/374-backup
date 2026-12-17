---
title: "Horizontal Pod Autoscaler (HPA)"
aliases:
  - "HorizontalPodAutoscaler（HPA）"
  - "Horizontal Pod Autoscaler"
  - "Horizontal Pod Autoscaler (HPA)"
  - "水平 Pod 自动扩缩容器（HPA）"
  - "HorizontalPodAutoscaler (HPA) Custom Metrics"
  - "HPA 基于自定义指标的扩缩容"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/scheduling
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Scheduling"
question_count: 3
---

# Horizontal Pod Autoscaler (HPA) · HorizontalPodAutoscaler（HPA）

> [!abstract] 一句话定义
> HPA 通过控制循环观测 CPU/内存利用率或自定义指标，自动调整 Deployment、ReplicaSet、StatefulSet 等控制器的副本数，实现应用层水平扩缩容。

## 核心要点
- **工作机制**：HPA 控制器（由 kube-controller-manager 运行）持续观测指标，根据当前指标与目标值的比值计算期望副本数，在负载升高时扩容、降低时缩容。
- **目标对象**：通过 `scale` 子资源调整 Deployment、ReplicaSet、StatefulSet 的副本数；副本数变化由相应控制器创建或删除 Pod，HPA 不直接逐个操作 Pod。
- **自定义指标方案**：部署 Prometheus 采集应用指标，配合 `prometheus-adapter` 实现 Kubernetes Custom Metrics API；kube-controller-manager 只执行扩缩容决策，本身不提供自定义指标数据源。
- **职责边界**：HPA 不提供网络访问入口（Service 职责），也不负责应用版本滚动发布（Deployment Controller 职责）。

| 组件 | 在 HPA 体系中的角色 |
| --- | --- |
| kube-controller-manager | 运行 HPA 控制器，计算并执行副本调整 |
| Metrics Server / cAdvisor | 提供内置 CPU、内存基础资源指标 |
| Prometheus + prometheus-adapter | 提供业务自定义指标（Custom Metrics API） |
| etcd | 存储集群状态，不提供监控指标数据源 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **不直接操作 Pod 或无副本对象**：HPA 通过控制器扩缩副本，ConfigMap、Secret 没有副本数，Node 也不是 HPA 的目标资源。
> - **指标数据源不可混淆**：cAdvisor 只提供基础资源指标；自定义业务指标需要 Prometheus + adapter，不能指望 kube-scheduler + etcd 单独供给。
> - **不替代 Service 与滚动发布**：HPA 只管副本数，不管稳定网络入口或版本滚动更新。

## 知识图谱关联
- **基础依赖**：[[Metrics Server (metrics.k8s.io)]] — 为 HPA 默认的 CPU/内存扩缩容提供指标数据
- **相关概念**：[[Deployment]] — HPA 通过 scale 子资源调整 Deployment 等控制器的副本数
- **易混对比**：[[Kubernetes Service]] — Service 提供稳定网络入口与负载均衡，HPA 只调整 Pod 副本数量

## 相关题目（共 3 题）
- [[05 - KCNA Practice Exam 5#Question 35|Exam 5 Q35]]：HPA 直接针对具有 scale 子资源的控制器对象（如 Deployment、ReplicaSet、StatefulSet）调整副本数。
- [[04 - KCNA Practice Exam 4#Question 23|Exam 4 Q23]]：基于观测到的 CPU 利用率或其他指标自动扩缩 Deployment/ReplicaSet Pod 数量的特性是 HPA。
- [[03 - KCNA Practice Exam 3#Question 37|Exam 3 Q37]]：让 HPA 基于自定义应用指标扩缩容需部署 Prometheus 并配合 prometheus-adapter 提供 Custom Metrics API。
