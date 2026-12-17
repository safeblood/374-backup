---
title: "Kubernetes Service"
aliases:
  - "Kubernetes Service 与服务发现"
  - "Kubernetes Services and Load Balancing"
  - "Kubernetes Service (Types and ClusterIP/NodePort)"
  - "Kubernetes Service and Service Discovery"
  - "Kubernetes Service Types"
  - "K8s Service"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 10
---

# Kubernetes Service · Kubernetes Service 与服务发现

> [!abstract] 一句话定义
> Kubernetes Service 是一层稳定的网络抽象，通过标签选择器将流量负载均衡到一组动态变化的 Pod 上，并为集群内外提供固定的访问入口与服务发现能力。

## 核心要点
- **稳定入口与负载均衡**：Pod 的 IP 随重建、扩缩容和重调度动态变化，Service 通过 `spec.selector` 关联一组健康 Pod，为其提供稳定的虚拟 IP（`ClusterIP`）和 DNS 名称，调用方无需追踪底层 Pod 的变化。
- **服务发现与 `kubectl expose`**：服务发现（Service Discovery）指服务之间能够在网络中相互定位并通信的机制；对现有 Pod、Deployment 或 ReplicaSet 执行 `kubectl expose` 创建的资源就是 Service，从而为指定端口建立网络入口和负载均衡。
- **四种标准 Service 类型**：

  | 类型 | 作用范围与核心特点 |
  |---|---|
  | `ClusterIP`（默认） | 分配仅集群内部可达的虚拟 IP，供集群内服务通信；不开放节点静态端口，也不直接配置外部云负载均衡器。 |
  | `NodePort` | 在 `ClusterIP` 基础上扩展：保留内部虚拟 IP 供集群内发现，同时在每个节点开放固定静态端口，通过 `<NodeIP>:<固定端口>` 将外部流量转发至后端 Pod；不会自动配置云负载均衡器。 |
  | `LoadBalancer` | 进一步集成云厂商 API，自动配置外部负载均衡器，将外部流量路由到节点端口。 |
  | `ExternalName` | 通过 DNS `CNAME` 记录将 Service 名称映射到外部 DNS 名称；不使用选择器，也不分配集群虚拟 IP。 |

- **无头服务补充**：将 `spec.clusterIP` 设置为 `None` 可创建 Headless Service，不分配虚拟 IP，DNS 直接返回后端 Pod IP 列表，常与 StatefulSet 配合。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **职责混淆**：Service 只提供稳定网络入口与负载均衡，不负责 Pod 故障自愈重启；Deployment/ReplicaSet 管理版本发布与副本扩缩容；CronJob 调度定时任务；PV 管理持久化存储；kube-scheduler 负责 Pod 放置；node controller 负责节点组件健康检查；cert-manager/kubelet 负责 TLS 证书相关生命周期。
> - **虚构类型名**：`NodeLink`、`InternalName`、`DataBalancer`、`ClusterNode` 均不是合法的 Kubernetes Service 类型。
> - **NodePort 误区**：NodePort 仍然分配 `ClusterIP`，并非直接使用 Pod 物理 IP 对外路由，也不会自动创建云负载均衡器。
> - **ClusterIP 误区**：`ClusterIP` 不自动暴露静态节点端口，也不直接配置外部云 LB；`ExternalName` 仅返回外部 DNS 的 CNAME，不分配集群虚拟 IP。
> - **expose 命令混淆**：`kubectl expose` 创建的是 Service，而不是 Deployment、Ingress、ConfigMap 或 ReplicaSet。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Service 通过 Label Selector 将流量路由到后端健康 Pod。
- **相关概念**：[[Endpoints and EndpointSlice]] — 记录并维护 Service 匹配到的后端 Pod IP 与端口列表。
- **相关概念**：[[Kubernetes Service Discovery and CoreDNS]] — 将 Service 名称解析为 ClusterIP 实现集群内服务发现。
- **易混对比**：[[Headless Service]] — 不分配 ClusterIP，直接通过 DNS 暴露单个 Pod 地址。
- **进阶关联**：[[Ingress]] — 在 Service 之上提供七层 HTTP/HTTPS 统一入口与路由。
- **进阶关联**：[[Cloud Controller Manager (CCM)]] — 云厂商实现中负责为 `LoadBalancer` 类型 Service 创建外部负载均衡器。

## 相关题目（共 10 题）
- [[02 - KCNA Practice Exam 2#Question 12|Exam 2 Q12]]：考查 Service 的核心定位——为动态变化的一组 Pod 提供稳定的网络访问入口与负载均衡。
- [[02 - KCNA Practice Exam 2#Question 18|Exam 2 Q18]]：考查 Kubernetes 四种主要 Service 类型（ClusterIP、NodePort、LoadBalancer、ExternalName）的辨识。
- [[02 - KCNA Practice Exam 2#Question 60|Exam 2 Q60]]：考查负载均衡的本质——将传入请求分发到后端健康的 Pod，而非负责容器重启自愈。
- [[03 - KCNA Practice Exam 3#Question 2|Exam 3 Q2]]：考查 Service 独有的核心能力，即为动态 Pod 组提供稳定的虚拟 IP 与 DNS 服务发现。
- [[03 - KCNA Practice Exam 3#Question 4|Exam 3 Q4]]：考查 Kubernetes 中 Service 类型的数量（四种）及其分类。
- [[03 - KCNA Practice Exam 3#Question 6|Exam 3 Q6]]：考查 NodePort 在 ClusterIP 基础上的扩展能力，即通过各节点固定端口接收外部流量并保留内部虚拟 IP。
- [[04 - KCNA Practice Exam 4#Question 10|Exam 4 Q10]]：考查服务发现（Service Discovery）的定义，即借助稳定 IP 与 DNS 定位后端服务而无需关心 Pod 动态变化。
- [[04 - KCNA Practice Exam 4#Question 12|Exam 4 Q12]]：考查负责将一组运行中 Pod 暴露为网络服务的组件是 Service。
- [[04 - KCNA Practice Exam 4#Question 16|Exam 4 Q16]]：考查执行 `kubectl expose` 命令时创建的 Kubernetes 资源是 Service。
- [[05 - KCNA Practice Exam 5#Question 22|Exam 5 Q22]]：考查默认 ClusterIP 类型 Service 的特征——分配仅集群内部可访问的虚拟 IP。
