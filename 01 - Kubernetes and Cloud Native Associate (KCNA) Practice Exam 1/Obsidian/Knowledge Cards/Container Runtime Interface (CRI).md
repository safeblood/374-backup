---
title: "Container Runtime Interface (CRI)"
aliases:
  - "容器运行时接口（CRI）"
  - "Kubelet and Container Runtime Interface (CRI)"
  - "Kubelet 与容器运行时接口（CRI）"
  - "容器运行时接口（CRI）与运行时故障"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 6
---

# Container Runtime Interface (CRI) · 容器运行时接口（CRI）

> [!abstract] 一句话定义
> CRI 是 kubelet 与容器运行时之间的标准化 gRPC 接口，解耦 Kubernetes 与底层容器运行时，使 containerd、CRI-O 等运行时能以统一方式被调用。

## 核心要点
- **核心作用**：CRI 定义了 kubelet 与容器运行时交互的标准 API（基于 gRPC），本身不是执行代理，也不负责调度或网络负载均衡。
- **兼容范围**：containerd、CRI-O 均实现了 CRI；Kata Containers 也可通过兼容 CRI 的运行时层接入；VirtualBox 是虚拟机 Hypervisor，与 CRI 不兼容。
- **kubelet 的指挥与资源管控**：kubelet 解析 Pod 定义，通过 CRI 调用运行时创建、删除和管理容器；同时根据 Pod 的 `resources` 配置设置并维护 cgroups，直接监控和执行 CPU、内存资源边界，并向 API Server 汇报节点与 Pod 状态。
- **运行时故障的影响**：节点容器运行时不工作时，kubelet 无法启动新 Pod；但已运行的存量容器可能继续存活，不会立即全部终止。
- **节点与网络表现**：运行时故障通常导致节点变为 `NotReady`，控制平面不会自动删除该节点；跨节点网络由 CNI 和 kube-proxy 负责，不受容器运行时故障影响。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **VirtualBox 不兼容 CRI**：VirtualBox 是虚拟机 Hypervisor，不是容器运行时。
> - **CRI vs CNI vs 其他组件**：CRI 管容器运行时接口，CNI 管容器网络，Scheduler 管 Pod 调度，监控组件管指标采集。
> - **运行时故障 ≠ 存量 Pod 立即全灭**：新 Pod 无法启动、节点 NotReady，但运行中的容器通常不会立即被全部杀死，控制平面也不会自动删除节点。
> - **主次关系不可颠倒**：kubelet 读取 Pod 定义并通过 CRI 指挥运行时；kube-proxy、API Server、Scheduler 及控制平面的控制器均不是节点上的容器资源执行者。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — kubelet 是 CRI 的客户端，负责解析 Pod 并通过 CRI 下发容器操作与 cgroups 限制
- **相关概念**：[[Container Runtimes (runc, containerd, CRI-O)]] — containerd 与 CRI-O 是 CRI 的主要实现
- **易混对比**：[[Container Network Interface (CNI)]] — CNI 负责容器网络接入，CRI 负责容器生命周期管理

## 相关题目（共 6 题）
- [[02 - KCNA Practice Exam 2#Question 1|Exam 2 Q1]]：与 Kubernetes CRI 不兼容的技术是虚拟机 Hypervisor（如 VirtualBox）。
- [[02 - KCNA Practice Exam 2#Question 7|Exam 2 Q7]]：CRI 的主要目的是标准化 kubelet 与容器运行时之间的交互接口。
- [[02 - KCNA Practice Exam 2#Question 9|Exam 2 Q9]]：节点容器运行时故障时，新 Pod 无法启动且节点通常 NotReady，但已运行容器不会立即全部终止。
- [[03 - KCNA Practice Exam 3#Question 20|Exam 3 Q20]]：与 CRI 交互的 Kubernetes 组件是节点上的 kubelet。
- [[03 - KCNA Practice Exam 3#Question 23|Exam 3 Q23]]：直接根据 Pod spec 设置并维护 cgroups、监控执行 CPU/内存边界的节点代理是 kubelet。
- [[03 - KCNA Practice Exam 3#Question 58|Exam 3 Q58]]：节点上按 Pod 定义负责运行容器的是容器运行时（由 kubelet 通过 CRI 调用）。
