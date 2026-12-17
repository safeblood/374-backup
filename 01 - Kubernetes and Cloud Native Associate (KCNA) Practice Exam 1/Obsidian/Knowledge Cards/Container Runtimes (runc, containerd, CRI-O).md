---
title: "Container Runtimes (runc, containerd, CRI-O)"
aliases:
  - "容器运行时：runc、containerd 与 CRI-O"
  - "Container Runtime on Worker Nodes"
  - "工作节点上的容器运行时"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 3
---

# Container Runtimes (runc, containerd, CRI-O) · 容器运行时：runc、containerd 与 CRI-O

> [!abstract] 一句话定义
> 容器运行时是工作节点上直接负责创建、启动、停止和监控容器进程的软件组件，通过 CRI 接收 kubelet 指令，并在底层遵循 OCI 规范运行容器。

## 核心要点
- **节点上的直接执行者**：Container Runtime 直接负责运行容器并管理其生命周期；kubelet 只负责管理 Pod 并调用运行时，不直接执行容器进程。
- **runc**：OCI Runtime Specification 的官方参考实现（reference implementation），轻量、可移植，负责直接创建和启动容器。
- **containerd**：通用的高层容器运行时守护进程（daemon），支持 CRI，管理镜像与容器生命周期，内部同样调用 `runc` 等底层 OCI 运行时。
- **CRI-O**：专为 Kubernetes 设计的轻量级容器运行时，原生符合 Kubernetes CRI，底层通过 OCI 运行时运行容器。

| 运行时 | 核心定位 | 关键考点 |
| --- | --- | --- |
| runc | OCI 运行时规范的参考实现 | 底层直接创建/启动容器 |
| containerd | 通用高层容器运行时守护进程 | 支持 CRI，内部调用 runc |
| CRI-O | 专为 Kubernetes 设计的轻量级运行时 | 原生符合 CRI |
| Docker | 容器化平台/产品 | 使用 OCI 规范，非参考实现 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Docker 不是参考实现**：Docker 是采用 OCI 规范的容器平台，OCI 运行时规范的参考实现是 `runc`。
> - **containerd ≠ 专为 K8s 设计**：containerd 是通用容器运行时守护进程；专为 Kubernetes 设计且原生符合 CRI 的轻量级运行时是 CRI-O。
> - **kubelet 不直接运行容器**：kubelet 通过 CRI 指挥运行时，真正执行容器进程的是容器运行时。
> - **LXC 不符合 CRI**：LXC 是 Linux 内核隔离特性的用户空间接口，不是符合 CRI 的 Kubernetes 容器运行时。

## 知识图谱关联
- **基础依赖**：[[Open Container Initiative (OCI)]] — runc 实现 OCI 运行时规范，containerd 与 CRI-O 遵循 OCI 镜像和运行时标准
- **相关概念**：[[Container Runtime Interface (CRI)]] — kubelet 通过 CRI 调用 containerd 和 CRI-O 管理容器
- **易混对比**：[[kubelet]] — kubelet 是节点 Pod 管理代理，容器运行时是真正执行容器进程的组件

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 1|Exam 1 Q1]]：OCI 运行时规范的官方参考实现是 runc。
- [[01 - KCNA Practice Exam 1#Question 3|Exam 1 Q3]]：专为 Kubernetes 设计、符合 CRI 的轻量级容器运行时是 CRI-O。
- [[01 - KCNA Practice Exam 1#Question 38|Exam 1 Q38]]：Kubernetes 节点上直接负责运行容器的组件是容器运行时（如 containerd、CRI-O）。
