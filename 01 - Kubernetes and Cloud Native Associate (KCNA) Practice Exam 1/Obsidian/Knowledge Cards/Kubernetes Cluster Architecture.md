---
title: "Kubernetes Cluster Architecture"
aliases:
  - "Kubernetes 集群架构（控制平面与节点）"
  - "Kubernetes Control Plane"
  - "Kubernetes 控制平面"
  - "Kubernetes Control Plane Components"
  - "Kubernetes 控制平面与节点组件"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 8
---

# Kubernetes Cluster Architecture · Kubernetes 集群架构（控制平面与节点）

> [!abstract] 一句话定义
> Kubernetes 集群采用控制平面（Control Plane）与工作节点（Worker Nodes）职责分离的分布式架构，通过核心组件协同将用户声明的期望状态持续调谐为实际运行状态。

## 核心要点
- **控制平面负责全局编排与管理**：运行 `kube-apiserver`、`etcd`、`kube-scheduler`、`kube-controller-manager`（以及对接云厂商的 `cloud-controller-manager`），通过控制器维护期望状态、做出调度决策并持久化集群状态。
- **工作节点负责运行实际负载**：每个节点运行 `kubelet`（节点代理，管理本节点 Pod/容器生命周期）、`kube-proxy`（维护节点网络规则与 Service 流量转发）以及容器运行时（如 `containerd`、`CRI-O`）。
- **调度器与节点代理的分工**：`kube-scheduler` 在控制平面执行过滤（Filtering）、打分（Scoring）并向 API Server 提交 Binding 将 Pod 绑定到节点；`kubelet` 与 `kube-proxy` 均不参与调度决策。
- **云控制器管理器（CCM）**：`cloud-controller-manager` 属于控制平面，负责调用底层云厂商 API 管理云路由（routes）、负载均衡器和持久云盘生命周期。
- **对象层级自顶向下**：`Cluster`（集群）→ `Node`（物理或虚拟工作节点）→ `Pod`（最小可部署/可执行单元，封装一个或多个容器）→ `Container`（运行具体应用）；同一 Pod 内的容器共享网络命名空间、存储卷与生命周期。

| 控制平面组件 | 节点组件 |
| --- | --- |
| `kube-apiserver`、`etcd`、`kube-scheduler`、`kube-controller-manager`、`cloud-controller-manager` | `kubelet`、`kube-proxy`、容器运行时（`containerd` / `CRI-O`） |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **以偏概全或混淆层级**：`kube-controller-manager` 和 `kube-scheduler` 只是控制平面的组成部分，不能代表整体管理；`kubelet` 是节点代理而非全局管理者。
> - **控制平面与节点组件混淆**：`kube-proxy`、`kubelet` 和容器运行时属于节点基础设施，不是控制平面组件；`Helm` 只是外部包管理工具，也不是控制平面组件。
> - **职责张冠李戴**：调度决策属于 `kube-scheduler`（不是 `kubelet` 或 API Server）；本节点容器生命周期管理属于 `kubelet`（不是 `kube-scheduler`）；Service 流量转发由 `kube-proxy` 配合网络机制完成。
> - **对象层级颠倒**：最小可执行单元是 `Pod`（不是 Cluster、Node、Namespace 或 Service）；层级是 `Cluster → Node → Pod → Container`，不能颠倒为 Node 包含 Cluster 或 Container 包含 Pod。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 集群所有资源操作的统一入口，串联控制平面与节点组件
- **基础依赖**：[[etcd]] — 持久化存储集群期望状态与实际状态的事实来源
- **相关概念**：[[kube-scheduler]] — 执行 Pod 过滤、打分与绑定，决定 Pod 落在哪个节点
- **相关概念**：[[kube-controller-manager]] — 运行集群级控制循环，维持期望状态
- **易混对比**：[[kubelet]] 与 [[kube-proxy]] — 运行在每个工作节点上的代理组件，常被误认为控制平面组件

## 相关题目（共 8 题）
- [[01 - KCNA Practice Exam 1#Question 4|Exam 1 Q4]]：负责集群整体管理并协调工作节点的是控制平面（Control Plane）
- [[01 - KCNA Practice Exam 1#Question 32|Exam 1 Q32]]：控制平面与 Worker 节点的功能职责分离
- [[02 - KCNA Practice Exam 2#Question 27|Exam 2 Q27]]：执行节点过滤、打分和绑定调度的组件是 `kube-scheduler`
- [[02 - KCNA Practice Exam 2#Question 33|Exam 2 Q33]]：`kube-proxy` 属于节点基础设施而非控制平面组件
- [[02 - KCNA Practice Exam 2#Question 61|Exam 2 Q61]]：`kubelet` 的核心职责是在本节点按 Pod 规范管理容器生命周期
- [[03 - KCNA Practice Exam 3#Question 39|Exam 3 Q39]]：识别控制平面组件（如 `cloud-controller-manager`），排除节点组件与外部工具
- [[03 - KCNA Practice Exam 3#Question 41|Exam 3 Q41]]：集群环境的正确层级顺序为 Cluster → Node → Pod → Container
- [[03 - KCNA Practice Exam 3#Question 59|Exam 3 Q59]]：Pod 是封装共享资源的最小可执行单元
