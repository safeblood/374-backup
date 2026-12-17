---
title: "Service Mesh"
aliases:
  - "Service Mesh 服务网格"
  - "Service Mesh"
  - "Istio Service Mesh"
  - "Istio 服务网格"
  - "Service Mesh and Envoy Proxy"
  - "Service Mesh and Linkerd"
  - "服务网格架构（数据平面与控制平面）"
  - "服务网格与 Envoy 代理"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 6
---

# Service Mesh · Service Mesh 服务网格

> [!abstract] 一句话定义
> Service Mesh（服务网格）是专门处理微服务间东西向通信的基础设施层，通过数据平面代理与控制平面协同，为应用透明提供流量管理、安全和可观测性能力。

## 核心要点
- **核心职责**：管理服务间通信（service-to-service communication），无需修改业务代码即可实现负载均衡、服务发现、流量控制、mTLS 加密和遥测采集，侧重集群内**东西向流量**。
- **架构分层**：
  - **数据平面（Data Plane）**：以 Sidecar 形式注入 Pod 的代理（事实标准为 **Envoy Proxy**），拦截并处理出入站流量，执行负载均衡、流量路由、安全与遥测采集。
  - **控制平面（Control Plane）**：统一管理和下发配置、证书与策略，决定数据平面代理的行为。
- **主流实现对比**：
  - **Istio**：面向微服务的综合性服务网格，提供重试、熔断、故障注入等高级流量管理，以及 mTLS、认证策略等安全功能；构建在 Kubernetes 等容器编排平台之上，关注运行时服务间通信而非容器生命周期或 CI/CD。
  - **Linkerd**：专为 Kubernetes 设计的服务网格实现，以轻量、简单和易用著称。
  - **Cilium**：更侧重基于 eBPF 的网络与安全（亦可提供服务网格能力）。
- **代理选型对比**：Envoy 是服务网格数据平面主流标准；HAProxy 偏传统负载均衡；NGINX 偏 Web 服务器/反向代理；Traefik 偏动态反向代理与 Ingress 控制器。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **职责混淆**：持久化存储由存储方案负责；批处理任务由 Kubernetes Job/CronJob 负责；监控与日志只是网格附加的可观测性能力而非核心定义；容器生命周期编排和 CI/CD 也不属于 Istio 的主要技术分类。
> - **组件混淆**：Pod/Node、Deployment/ReplicaSet 属于 Kubernetes 基础资源，ConfigMap/Secret 是通用配置资源，均非服务网格自身的架构分层组件。
> - **工具分类混淆**：Traefik（HTTP 反向代理/负载均衡）、MetalLB（裸金属集群负载均衡）、Weave Net（Pod 网络 fabric）、Helm（包管理器）、Kubernetes Dashboard（Web 管理界面）、Knative（Serverless 平台）均不等同于完整服务网格。

## 知识图谱关联
- **基础依赖**：[[Sidecar Pattern]] — 服务网格通过向 Pod 注入 Sidecar 代理容器透明接管出入站流量。
- **相关概念**：[[Envoy Proxy]] — 服务网格数据平面代理的事实标准（如 Istio 使用 Envoy）。
- **相关概念**：[[Distributed Tracing]] — 网格代理自动采集调用链遥测数据，支撑分布式追踪与可观测性。
- **易混对比**：[[Ingress]] — Ingress 处理集群北向入口流量，服务网格主要治理集群内东西向微服务通信。
- **进阶标准**：[[Service Mesh Interface (SMI)]] — 为不同服务网格实现定义统一的交互接口规范。

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 45|Exam 1 Q45]]：考查服务网格的核心特性——管理服务间网络流量并提供负载均衡、服务发现、加密与流量控制。
- [[02 - KCNA Practice Exam 2#Question 64|Exam 2 Q64]]：考查服务网格中常用于透明接管入站和出站流量的数据平面代理项目是 Envoy Proxy。
- [[03 - KCNA Practice Exam 3#Question 63|Exam 3 Q63]]：考查专为 Kubernetes 设计且以轻量易用著称的服务网格实现是 Linkerd。
- [[04 - KCNA Practice Exam 4#Question 50|Exam 4 Q50]]：考查服务网格实现的常见组件——数据平面（代理）与控制平面（配置管理）。
- [[05 - KCNA Practice Exam 5#Question 16|Exam 5 Q16]]：考查用于控制、保护和观测微服务交互并提供高级流量管理的综合工具是 Istio。
- [[05 - KCNA Practice Exam 5#Question 28|Exam 5 Q28]]：考查云原生微服务工具分类中 Istio 的主要定位——服务网格（运行时服务间通信治理）。
