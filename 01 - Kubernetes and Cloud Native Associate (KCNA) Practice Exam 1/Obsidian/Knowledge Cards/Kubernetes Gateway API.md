---
title: "Kubernetes Gateway API"
aliases:
  - "Kubernetes Gateway API"
  - "Gateway API"
  - "Kubernetes Gateway API 多租户网关"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 6
---

# Kubernetes Gateway API · Kubernetes Gateway API

> [!abstract] 一句话定义
> Kubernetes Gateway API 是 SIG-Network 推出的新一代标准化 L4/L7 流量管理 API，通过面向角色的资源模型实现基础设施与应用路由的职责分离，是 Ingress 的演进方向。

## 核心要点
- **标准化框架**：为进入 Kubernetes Service 的流量提供标准化的 L4（TCP/UDP）和 L7（HTTP/gRPC/TLS）路由、负载均衡和 TLS 终止配置，并允许厂商通过自定义资源与策略扩展（如 WAF 集成）。
- **四大核心资源分工**：
  - `GatewayClass`：定义网关的类别/控制器实现（集群级，由平台团队管理）。
  - `Gateway`：配置具体的网关基础设施、地址与监听器（Listeners，绑定端口/协议/TLS）。
  - `HTTPRoute`：定义基于 `host`、`path`、`header` 等条件的应用路由规则，将匹配请求转发到后端 Service。
  - `ReferenceGrant`：显式授权跨命名空间的对象引用（如允许某命名空间的 Route 引用另一命名空间的资源）。
- **关注点分离（Separation of Concerns）**：采用面向角色的资源模型——基础设施/平台团队负责管理 `GatewayClass` 和 `Gateway`（跨集群网关绑定与监听器），应用团队独立声明 `HTTPRoute` 等路由规则，使多个团队能更安全地共享同一数据平面。
- **相比 Ingress 的优势**：摆脱厂商特定注解的混杂配置；原生支持 HTTPRoute 按权重流量拆分（便于蓝绿/金丝雀部署）和可扩展策略挂载（如 WAF）；避免为每个命名空间单独创建 LoadBalancer 类型 Service 带来的高成本与治理缺失。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **资源职责混淆**：`HTTPRoute` 负责路由匹配与后端转发，`Gateway` 负责监听器与基础设施入口，`GatewayClass` 对应控制器实现，`ReferenceGrant` 负责跨命名空间引用授权，四者不可混为一谈。
> - **非独有优势**：给传统 Ingress 加注解、使用 RBAC 或通过普通 Service 暴露应用，都不是 Gateway API 独有的架构优势。
> - **能力边界**：基于指标的扩缩容由 HPA 负责；mTLS 加密主要由服务网格或相关安全机制实现（NetworkPolicy 本身不提供加密）；内部 DNS 由 CoreDNS 负责；NetworkPolicy 只管 Pod 间 L3/L4 流量，不管理 L4/L7 网关。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — HTTPRoute 等路由规则最终引用后端 Service 转发流量。
- **易混对比**：[[Ingress]] — Gateway API 以角色分离和显式资源模型取代 Ingress 的注解式厂商扩展。
- **相关概念**：[[CustomResourceDefinition (CRD)]] — Gateway API 通过 CRD 与控制器在集群中扩展实现。
- **发布协同**：[[Canary Deployment]] — HTTPRoute 原生流量权重拆分可直接支撑金丝雀/蓝绿发布。
- **易混对比**：[[Kubernetes NetworkPolicy]] — NetworkPolicy 管 Pod 间 L3/L4 防火墙，Gateway API 管入口 L4/L7 流量路由。

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 44|Exam 1 Q44]]：考查标准化 L4/L7 流量管理（含负载均衡与 TLS）并支持厂商扩展的 API 是 Gateway API。
- [[02 - KCNA Practice Exam 2#Question 38|Exam 2 Q38]]：考查 Gateway API 相比标准 Ingress 的优势——原生 HTTPRoute 流量拆分与可扩展策略挂载（如 WAF 集成）。
- [[02 - KCNA Practice Exam 2#Question 42|Exam 2 Q42]]：考查 HTTPRoute 资源的角色——定义基于主机、路径、请求头的路由规则并转发到后端服务。
- [[02 - KCNA Practice Exam 2#Question 59|Exam 2 Q59]]：考查多集群/多团队环境下 Gateway API 如何实现平台团队管基础设施绑定、开发者声明路由规则。
- [[04 - KCNA Practice Exam 4#Question 58|Exam 4 Q58]]：考查从 Ingress 迁移到 Gateway API 的核心收益——面向角色的职责分离与更安全的多租户流量管理。
- [[05 - KCNA Practice Exam 5#Question 59|Exam 5 Q59]]：考查 Gateway API 在集群中的主要功能——标准化控制进入 Service 的请求路由与流量管理。
