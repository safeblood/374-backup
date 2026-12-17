---
title: "Cloud Controller Manager (CCM)"
aliases:
  - "云控制器管理器（CCM）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 1
---

# Cloud Controller Manager (CCM) · 云控制器管理器（CCM）

> [!abstract] 一句话定义
> Cloud Controller Manager（CCM）将 Kubernetes 与底层云厂商 API 集成，负责管理云负载均衡器、云节点等基础设施资源的生命周期。

## 核心要点
- **云厂商集成**：CCM 负责 Kubernetes 与底层公有云/私有云 API 的交互，管理 LoadBalancer、云节点等云资源的生命周期。
- **LoadBalancer 排障**：当 `type: LoadBalancer` 的 Service 长时间卡在 `pending` 状态时，通常应排查 CCM 的云凭证、配额或云厂商 API 供给错误。
- **组件职责分工**：kube-scheduler 只负责 Pod 节点选择；容器运行时只运行容器；kube-controller-manager 中的 Node Controller 负责节点注册与状态监控，不负责向云厂商申请创建负载均衡器。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **kube-scheduler 不管云服务**：它只给 Pod 选节点，不创建云负载均衡器。
> - **容器运行时不申请云资源**：它只负责在节点上运行容器。
> - **Node Controller ≠ CCM**：Node Controller 负责节点注册和状态监控；在托管公有云 K8s 中，创建云负载均衡器是 CCM 的职责。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — CCM 是连接 Kubernetes 控制平面与云厂商基础设施的桥梁
- **相关概念**：[[kube-controller-manager]] — 内置控制器与 CCM 中云专用控制器（云节点、云路由、云负载均衡）的分工
- **易混对比**：[[Kubernetes Service]] — Service 声明 LoadBalancer 类型，CCM 负责实际向云厂商供给负载均衡器

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 3|Exam 2 Q3]]：托管公有云 Kubernetes 中 LoadBalancer 卡在 pending 状态，最应排查云控制器管理器（CCM）。
