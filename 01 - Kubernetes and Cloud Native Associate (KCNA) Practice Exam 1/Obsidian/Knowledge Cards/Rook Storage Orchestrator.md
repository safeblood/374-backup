---
title: "Rook Storage Orchestrator"
aliases:
  - "Rook 云原生存储编排器"
  - "Rook 存储编排器"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/storage
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Storage"
question_count: 2
---

# Rook Storage Orchestrator · Rook 云原生存储编排器

> [!abstract] 一句话定义
> Rook 是以 Kubernetes Operator 模式运行的开源云原生存储编排器，自动化部署、扩展和管理 Ceph 等分布式存储系统的完整生命周期。

## 核心要点
- **云原生存储编排器**：Rook 是 Kubernetes 环境中广泛使用的开源云原生存储编排器（cloud-native storage orchestrator）。
- **Operator 模式**：自动化分布式存储系统（如 Ceph、EdgeFS 等）在 K8s 上的部署、引导、配置、扩缩容和生命周期管理，将存储软件转变为自管理的云原生服务，而不只是执行一次安装。
- **能力互补**：Kubernetes 提供通用容器编排和扩展机制，Rook 补充面向 Ceph 等存储系统的专业知识，并通过 CSI 向工作负载提供存储卷。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **不是可观测性/服务网格工具**：Istio 是服务网格（流量/安全/可观测），Fluentd 是日志收集器，Prometheus 是指标监控与时序数据库，均非存储编排器。
> - **不是通用 IaC/配置管理工具**：Kubernetes 是通用容器编排器；Ansible 偏配置管理和 Playbook 自动化；Terraform 偏基础设施即代码（IaC）资源供应，都不是 Ceph 云原生存储编排器。

## 知识图谱关联
- **基础依赖**：[[Ceph Unified Storage]] — Rook 最典型的应用场景是在 Kubernetes 中自动化编排 Ceph 集群
- **相关概念**：[[Container Storage Interface (CSI)]] — Rook 通过 CSI 驱动将 Ceph 卷提供给 PVC
- **易混对比**：[[Service Mesh]] — Istio 等服务网格管微服务流量与可观测性，Rook 管存储编排

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 9|Exam 3 Q9]]：Kubernetes 环境中广泛用于云原生存储编排的软件是 Rook。
- [[05 - KCNA Practice Exam 5#Question 4|Exam 5 Q4]]：可自动化部署和管理 Ceph 的开源云原生存储编排器是 Rook。
