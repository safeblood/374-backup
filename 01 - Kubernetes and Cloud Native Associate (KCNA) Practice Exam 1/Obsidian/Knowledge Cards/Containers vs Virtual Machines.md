---
title: "Containers vs Virtual Machines"
aliases:
  - "容器与虚拟机架构对比"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 1
---

# Containers vs Virtual Machines · 容器与虚拟机架构对比

> [!abstract] 一句话定义
> 容器通过共享宿主机操作系统内核实现轻量级隔离，无需启动独立客户机 OS，因此在单台主机上比依赖 Hypervisor 的虚拟机具有更高的部署密度。

## 核心要点
- **高密度根因**：容器共享宿主机内核（host OS kernel），无需为每个工作负载启动独立的 OS 实例与系统进程，因此单主机部署密度（higher density）远高于虚拟机。
- **镜像内容差异**：容器镜像只打包应用及其依赖库，不包含独立的操作系统内核。
- **虚拟机架构**：VM 依赖 Hypervisor（如 KVM、Hyper-V）虚拟化硬件并运行独立的客户机操作系统，利用 Intel VT-x / AMD-V 等硬件辅助虚拟化扩展降低开销。
- **技术栈归属**：Hypervisor 属于虚拟机体系；containerd、runc 等属于容器运行时体系，虚拟机不依赖容器运行时。

| 维度 | 容器（Containers） | 虚拟机（Virtual Machines） |
| --- | --- | --- |
| 内核 | 共享宿主机 OS 内核 | 每个 VM 独立客户机内核 |
| 隔离层 | Namespaces + cgroups | Hypervisor + 硬件辅助虚拟化 |
| 镜像内容 | 应用与依赖库（无内核） | 完整客户机 OS + 应用 |
| 单机密度 | 高、启动快 | 相对较低、启动较慢 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **VT-x / AMD-V 属于虚拟机**：硬件辅助虚拟化扩展服务于 Hypervisor，不是容器实现高密度的原因。
> - **容器镜像不含独立内核**：把独立内核打包进镜像的是虚拟机镜像。
> - **Hypervisor ≠ containerd**：前者虚拟化硬件运行 VM，后者管理容器生命周期。

## 知识图谱关联
- **基础依赖**：[[Linux cgroups vs Namespaces]] — 容器共享宿主内核，依靠 namespaces 和 cgroups 实现隔离与资源限制
- **相关概念**：[[Sandboxed Container Runtimes (Kata Containers and gVisor)]] — 在容器轻量体验与虚拟机强隔离之间折中的运行时方案
- **易混对比**：[[Container Runtimes (runc, containerd, CRI-O)]] — 容器运行时管理容器进程，Hypervisor 管理虚拟机

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 4|Exam 4 Q4]]：容器相比虚拟机能在单主机实现更高部署密度的独特特性是共享宿主机操作系统内核。
