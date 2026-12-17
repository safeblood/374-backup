---
title: "Open Policy Agent (OPA)"
aliases:
  - "开放策略代理（OPA）"
  - "Open Policy Agent (OPA)"
  - "开放策略代理 OPA"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 2
---

# Open Policy Agent (OPA) · 开放策略代理（OPA）

> [!abstract] 一句话定义
> Open Policy Agent（OPA）是 CNCF 开源的通用策略引擎，通过声明式 Rego 语言在 Kubernetes 中校验 API 请求并强制执行跨技术栈的统一策略。

## 核心要点
- **核心定位**：通用的策略即代码（Policy as Code）引擎，将策略决策与业务逻辑解耦，提供跨技术栈统一声明与强制执行策略的能力（如准入控制、网络策略校验）。
- **策略语言**：使用声明式语言 **Rego** 编写策略规则。
- **在 K8s 中的应用**：可与 Kubernetes 集成验证 API 请求，通常通过**准入 Webhook（如 OPA Gatekeeper）**在全集群范围校验和拦截违规 API 请求（例如拦截不合规的 Pod 创建）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **职责混淆**：负载均衡与流量管理由 Ingress Controller 或 Service Mesh 负责；持久化存储由 PV/StatefulSet/PVC 负责；监控日志由 Prometheus/Grafana/Fluentd 负责——OPA 不是服务网格、监控或存储管理工具。

## 知识图谱关联
- **相关概念**：[[Pod Security Admission (PSA) and PSS]] — PSA 提供内置安全基线，OPA/Kyverno 提供可编程的自定义策略准入控制。
- **相关概念**：[[Kubernetes API Server]] — OPA 通过准入 Webhook 机制接入 API Server 请求链路。
- **安全协同**：[[Kubernetes RBAC]] — RBAC 负责标准 API 授权，OPA 负责复杂的上下文策略校验。
- **供应链安全**：[[Secure Container Image Building]] — OPA 可在准入阶段强制校验镜像来源与构建安全策略。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 22|Exam 1 Q22]]：考查 OPA 在 Kubernetes 中的正确描述——通用策略引擎，可集成验证 API 请求并在全集群执行策略。
- [[02 - KCNA Practice Exam 2#Question 24|Exam 2 Q24]]：考查 OPA 的主要用途——使用 Rego 语言编写策略并通过准入控制等机制校验和强制执行策略。
