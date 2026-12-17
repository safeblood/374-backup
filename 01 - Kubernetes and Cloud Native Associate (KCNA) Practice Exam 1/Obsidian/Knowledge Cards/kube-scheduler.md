---
title: "kube-scheduler"
aliases:
  - "kube-scheduler 调度器"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/scheduling
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Scheduling"
question_count: 1
---

# kube-scheduler · kube-scheduler 调度器

> [!abstract] 一句话定义
> kube-scheduler 监听尚未分配节点（Pending）的 Pod，综合资源可用性、亲和性等约束为其选择最佳工作节点，并将绑定结果写回 API Server。

## 核心要点
- **触发时机**：当新建 Pod 处于 `Pending` 状态且尚未分配节点（`spec.nodeName` 为空）时，触发 kube-scheduler 为其选择工作节点。
- **决策依据**：综合考虑节点资源可用性（节点可分配资源与 Pod requests）、节点亲和性/反亲和性（affinity / anti-affinity）、污点与容忍（taints / tolerations）等约束完成节点选择。
- **结果绑定**：选定节点后，kube-scheduler 通过绑定（binding）将结果写回 API Server，后续由该节点上的 kubelet 接手启动容器。
- **非触发事件**：Pod 删除、Pod 执行完成不会触发调度；新节点加入只是为未来待调度 Pod 增加候选节点；在节点上创建容器属于 kubelet 而非调度器的职责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Pod 删除或完成不触发调度**：只有未分配节点的待调度 Pod 才需要调度器介入。
> - **新节点加入只是扩充候选池**：不是调度器为存量已运行 Pod 重新选节点的触发器。
> - **选节点 ≠ 创建容器**：kube-scheduler 在控制平面做决策并绑定，真正在节点上启动容器的是 kubelet。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 调度器从 API Server 监听未绑定 Pod，并将节点绑定结果写回 API Server
- **相关概念**：[[Node Selection and Node Affinity]] — 调度器依据 nodeSelector 和节点亲和性规则过滤与优选节点
- **易混对比**：[[kubelet]] — kube-scheduler 决定 Pod 落在哪个节点，kubelet 在节点上启动容器

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 46|Exam 4 Q46]]：触发 kube-scheduler 为 Pod 分配节点的事件是新建 Pod 处于 Pending 且尚未绑定节点。
