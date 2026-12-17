---
title: "Ceph Unified Storage"
aliases:
  - "Ceph 统一分布式存储"
  - "Ceph Distributed Storage"
  - "Ceph 统一存储"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/storage
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Storage"
question_count: 2
---

# Ceph Unified Storage · Ceph 统一分布式存储

> [!abstract] 一句话定义
> Ceph 是开源、高度可扩展的统一分布式存储平台，在同一系统中原生提供块存储（RBD）、文件存储（CephFS）和对象存储（RADOS Gateway）。

## 核心要点
- **统一分布式存储**：Ceph 是可高度扩展的开源分布式存储系统，“统一存储”意味着同一平台可承载块、文件、对象三种接口的存储服务，而非只提供单一协议。
- **三种原生接口**：块存储通过 RBD（RADOS Block Device）提供；文件存储通过 CephFS 提供；对象存储通过 RADOS Gateway（兼容 S3/Swift）提供。
- **模块化与云原生集成**：模块化设计支持灵活扩展和部署，常通过 Rook 在 Kubernetes 中编排部署，并经 CSI 驱动作为 PV 后端供 PVC 使用。

| 存储接口 | Ceph 组件 | 协议/特性 |
| --- | --- | --- |
| 块存储 | RBD | RADOS Block Device |
| 文件存储 | CephFS | 分布式 POSIX 文件系统 |
| 对象存储 | RADOS Gateway (RGW) | 兼容 S3 / Swift |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Rook ≠ Ceph**：Rook 是 K8s 的存储编排器，自动化部署管理 Ceph 等后端，而非存储系统本身。
> - **其他存储产品对比**：GlusterFS 主要提供文件存储；OpenEBS 聚焦 K8s 块存储，不原生支持对象与文件接口；MinIO 主要提供对象存储；HDFS 面向 Hadoop 大数据工作负载；Swift 是 OpenStack 对象存储，均不具备 Ceph 的块、文件、对象一体化能力。

## 知识图谱关联
- **基础依赖**：[[PersistentVolume and PersistentVolumeClaim]] — Ceph RBD / CephFS 可作为 K8s PV 的后端存储
- **相关概念**：[[Rook Storage Orchestrator]] — Rook 以 Operator 方式在 Kubernetes 中部署和管理 Ceph
- **易混对比**：[[Ephemeral Storage]] — Ceph 提供跨节点持久化统一存储，与 Pod 级临时存储相对

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 17|Exam 1 Q17]]：原生支持块（RBD）、对象（RGW）和文件（CephFS）接口的高度可扩展分布式存储是 Ceph。
- [[05 - KCNA Practice Exam 5#Question 2|Exam 5 Q2]]：提供块、文件、对象一体化存储的开源分布式存储平台是 Ceph。
