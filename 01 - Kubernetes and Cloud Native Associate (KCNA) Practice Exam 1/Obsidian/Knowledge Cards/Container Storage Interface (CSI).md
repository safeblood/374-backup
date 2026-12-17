---
title: "Container Storage Interface (CSI)"
aliases:
  - "容器存储接口（CSI）"
  - "容器存储接口 CSI"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/storage
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Storage"
question_count: 3
---

# Container Storage Interface (CSI) · 容器存储接口（CSI）

> [!abstract] 一句话定义
> CSI 是由 CNCF 制定的开放标准，定义容器编排器与存储系统之间的统一接口，使存储驱动无需修改编排器核心即可跨平台接入并避免厂商锁定。

## 核心要点
- **开放标准与解耦**：CSI 由 CNCF 制定，将存储实现与容器编排器核心代码解耦；存储厂商基于开放规范开发驱动，即可在 Kubernetes、Docker Swarm、Mesos 等多种编排器上一致工作。
- **多云/混合云统一工作流**：不同云厂商和本地阵列实现 CSI 驱动后，均可通过相同的 Kubernetes 原语（StorageClass、PV、PVC）供给和管理存储卷，避免厂商锁定。
- **供给与挂载管理**：CSI 通过统一 API 接入、暴露和管理不同厂商的存储卷生命周期，无需在 K8s 内置特定厂商集成代码。
- **职责边界**：CSI 只标准化接口，不强制各后端性能一致，也不负责跨后端数据复制容灾；与容器执行接口 CRI、控制平面 TLS 通信加密及镜像仓库认证属于不同领域。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **不是内置集成或 K8s 专有**：CSI 不把存储逻辑集成进编排器核心，并非 K8s 专有，也不局限于私有驱动。
> - **不统一性能、不做容灾复制**：CSI 统一的是接口规范，不保证底层性能一致，也不会自动复制数据实现容灾，更不会用 ConfigMap 取代 PV/PVC。
> - **CSI ≠ CRI ≠ TLS**：CSI 管存储卷供给与挂载，CRI 管容器运行时，TLS/NetworkPolicy 管通信安全，镜像认证由 Secrets/运行时配置负责。

## 知识图谱关联
- **基础依赖**：[[PersistentVolume and PersistentVolumeClaim]] — 通过 CSI 驱动动态供给的存储最终呈现为 PV 供 PVC 绑定
- **相关概念**：[[Rook Storage Orchestrator]] — Rook 部署的 Ceph 等存储通过 CSI 驱动向 Kubernetes 提供卷
- **易混对比**：[[Container Runtime Interface (CRI)]] — CRI 面向容器生命周期，CSI 面向持久存储接入

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 11|Exam 1 Q11]]：CSI 通过开放标准解耦存储实现与编排器核心，实现跨平台兼容并避免厂商锁定。
- [[02 - KCNA Practice Exam 2#Question 19|Exam 2 Q19]]：CSI 让不同云厂商和本地阵列驱动通过统一的 StorageClass/PV/PVC 原语供给存储卷，支撑多云统一工作流。
- [[03 - KCNA Practice Exam 3#Question 13|Exam 3 Q13]]：CSI 规范的主要目的是定义容器编排器与存储系统之间的标准接口，统一接入和管理存储卷。
