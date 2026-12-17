---
title: "Lightweight Kubernetes Distributions (k3s)"
aliases:
  - "轻量级 Kubernetes 发行版（k3s）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 1
---

# Lightweight Kubernetes Distributions (k3s) · 轻量级 Kubernetes 发行版（k3s）

> [!abstract] 一句话定义
> k3s 是经 CNCF 认证的轻量级 Kubernetes 发行版，以单一二进制、低资源占用和简便安装著称，适合 IoT、边缘计算及资源受限环境。

## 核心要点
- 通过打包和精简组件降低部署与资源开销，同时保持与标准 Kubernetes 的兼容性和 CNCF 认证。
- 单一二进制简化了安装、升级和节点引导，适合快速构建小规模或边缘集群。
- 默认使用轻量的数据存储选择，也可按高可用需求采用外部数据库等架构。
- 适用于 IoT、边缘、开发测试和资源有限节点；选择发行版仍需评估高可用、网络和生态需求。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - OpenShift 是面向企业级场景的平台，组件和运维体系更重；EKS 是 AWS 托管 Kubernetes 服务，并非本题所指的轻量本地发行版。
> - Docker Swarm 是容器编排工具，不是 Kubernetes 发行版。
> - “轻量”不等于功能残缺或不受支持，k3s 仍可通过 CNCF 一致性认证。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — k3s 简化安装，但仍提供 Kubernetes 控制平面与节点能力。
- **相关概念**：[[Container Runtime Interface (CRI)]] — 发行版仍需通过标准接口对接容器运行时。
- **相关概念**：[[Cloud Native Computing Foundation (CNCF)]] — CNCF 认证确认其符合 Kubernetes 一致性要求。
- **易混对比**：[[Containers vs Virtual Machines]] — 轻量发行版与容器/虚拟机资源抽象是不同层次，不能混淆。

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 55|Exam 2 Q55]]：识别资源需求低、安装简便且适合 IoT/边缘的 k3s。
