---
title: "Cloud Native Security 4C's Framework"
aliases:
  - "云原生安全 4C 框架"
  - "Cloud Native Security 4C's Framework"
  - "4C's Framework"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 1
---

# Cloud Native Security 4C's Framework · 云原生安全 4C 框架

> [!abstract] 一句话定义
> 云原生安全 4C's 框架按安全边界从外到内、范围从最广到最具体，依次划分为 Cloud（云）、Clusters（集群）、Containers（容器）和 Code（代码）四个层次。

## 核心要点
- **正确层级顺序**（由外到内 / 范围由最广到最具体）：**Cloud -> Clusters -> Containers -> Code**。
- **各层职责**：
  - **Cloud**：底层云基础设施安全（物理、网络、虚拟化基础）。
  - **Clusters**：Kubernetes 集群配置、组件与编排安全（如 API Server、RBAC、NetworkPolicy、PSA）。
  - **Containers**：镜像与容器运行时安全（如镜像漏洞扫描、安全构建、运行时检测）。
  - **Code**：容器内运行的应用程序代码安全（如依赖漏洞、代码审计、安全编码）。
- **层层依赖**：各层环环相扣，底层基础设施的漏洞会直接影响其上层的集群、容器和代码。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **顺序颠倒误区**：不要记成由内向外的 `Code -> Containers -> Clusters -> Cloud`，也不要打乱 Cloud 与 Clusters 的包含关系；官方 4C's 顺序是由外向内逐层聚焦。

## 知识图谱关联
- **相关概念**：[[Kubescape Security Posture Assessment]] — 针对 4C's 中 Clusters 层进行配置合规与安全态势评估。
- **相关概念**：[[Falco]] — 针对 Containers 层提供运行时安全监控。
- **相关概念**：[[Software Bill of Materials (SBOM)]] — 保障 Code 与 Containers 层的软件供应链组件透明度。
- **相关概念**：[[Pod Security Admission (PSA) and PSS]] — 属于 Clusters 与 Containers 层之间的准入安全控制。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 12|Exam 3 Q12]]：考查云原生安全 4C's 框架的正确层级顺序——`Cloud -> Clusters -> Containers -> Code`。
