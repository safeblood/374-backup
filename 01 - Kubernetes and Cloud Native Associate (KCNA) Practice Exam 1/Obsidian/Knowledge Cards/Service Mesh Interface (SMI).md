---
title: "Service Mesh Interface (SMI)"
aliases:
  - "Service Mesh Interface（SMI）"
  - "Service Mesh Interface"
  - "服务网格接口（SMI）"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 1
---

# Service Mesh Interface (SMI) · Service Mesh Interface（SMI）

> [!abstract] 一句话定义
> Service Mesh Interface（SMI）是一套为 Kubernetes 服务网格定义标准化接口与数据模型的开放规范，旨在屏蔽不同网格实现之间的差异并提升互操作性。

## 核心要点
- **规范定位**：SMI 是为服务网格定义标准化接口的规范（Specification），而非某一个具体的服务网格产品。
- **通用抽象**：提供通用 API 和数据模型（如流量拆分、访问控制、可观测性指标接口），使上层应用与工具链能够以一致的方式与不同服务网格交互。
- **生态价值**：提高不同服务网格实现之间的**可替换性**与生态兼容性，避免上层工具绑定单一网格厂商。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **名称干扰替换**：`ServiceMeshArchitecture`（SMA）、`ServiceMeshProtocol`（SMP）和 `ServiceMeshFramework`（SMF）都不是广泛认可的标准名称，正确全称是 **Service Mesh Interface**（Architecture、Protocol、Framework 是对 Interface 的干扰替换）。
> - **与 Istio 混淆**：Istio 是一种具体的服务网格实现，而 SMI 是定义网格通用能力的接口规范。

## 知识图谱关联
- **基础依赖**：[[Service Mesh]] — SMI 建立在服务网格的数据平面/控制平面能力之上，为其定义统一接口。
- **相关概念**：[[Kubernetes Gateway API]] — 同为云原生网络领域的标准化 API 规范，分别面向网格互操作与集群入口流量管理。
- **相关概念**：[[CustomResourceDefinition (CRD)]] — SMI 规范在 Kubernetes 中通常以 CRD 形式落地接口对象。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 64|Exam 5 Q64]]：考查被公认为服务网格标准化接口规范的框架是 Service Mesh Interface（SMI）。
