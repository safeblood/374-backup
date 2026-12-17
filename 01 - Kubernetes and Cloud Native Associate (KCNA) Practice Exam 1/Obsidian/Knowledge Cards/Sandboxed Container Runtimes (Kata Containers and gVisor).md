---
title: "Sandboxed Container Runtimes (Kata Containers and gVisor)"
aliases:
  - "沙箱容器运行时（Kata Containers 与 gVisor）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 1
---

# Sandboxed Container Runtimes (Kata Containers and gVisor) · 沙箱容器运行时（Kata Containers 与 gVisor）

> [!abstract] 一句话定义
> 沙箱容器运行时通过轻量级虚拟机（Kata Containers）或用户态内核（gVisor）增强容器隔离强度，弥补传统共享宿主内核运行时安全性较弱的不足。

## 核心要点
- **Kata Containers**：为每个容器（或 Pod）启动轻量级虚拟机（lightweight VM）来运行容器，结合虚拟化硬件边界提供接近 VM 的强隔离。
- **gVisor**：在用户态实现内核（user-space kernel，如 Sentry），拦截并处理应用的系统调用，为容器提供沙箱化隔离环境。
- **传统运行时的局限**：标准运行时（如 containerd、CRI-O、rkt、LXC、Docker）主要依赖宿主机共享内核的 namespaces 和 cgroups 进行隔离，隔离强度不及虚拟化或用户态内核方案。
- **接入方式**：沙箱运行时可通过兼容 Kubernetes CRI 的运行时层（如 CRI-O / containerd 配置 RuntimeClass）接入集群。

| 方案 | 隔离机制 | 安全强度 |
| --- | --- | --- |
| Kata Containers | 轻量级虚拟机硬件边界 | 强隔离 |
| gVisor | 用户态内核拦截系统调用 | 沙箱隔离 |
| containerd / CRI-O / LXC | 共享内核 namespaces + cgroups | 常规隔离 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **常规运行时不等于强隔离**：Docker、containerd、rkt、LXC 等共享宿主内核，不属于虚拟化强隔离方案。
> - **CRI-O ≠ Docker Swarm**：CRI-O 是符合 Kubernetes CRI 的常规容器运行时，Docker Swarm 是容器编排工具，二者均非沙箱隔离技术代表。

## 知识图谱关联
- **基础依赖**：[[Containers vs Virtual Machines]] — Kata 借助虚拟机强隔离，gVisor 在用户态模拟内核拦截系统调用
- **相关概念**：[[Container Runtime Interface (CRI)]] — 沙箱运行时通过兼容 CRI 的运行时层接入 Kubernetes
- **易混对比**：[[Container Runtimes (runc, containerd, CRI-O)]] — 常规运行时共享宿主内核，沙箱运行时提供增强安全隔离

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 8|Exam 4 Q8]]：以虚拟化或用户态内核提供更强安全隔离的沙箱运行时是 Kata Containers 与 gVisor。
