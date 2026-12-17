---
title: "Container Network Interface (CNI)"
aliases:
  - "容器网络接口（CNI）"
  - "Container Network Interface"
  - "容器网络接口（CNI）插件"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 2
---

# Container Network Interface (CNI) · 容器网络接口（CNI）

> [!abstract] 一句话定义
> CNI（Container Network Interface）是 Kubernetes 与容器网络插件之间的标准接口，负责为 Pod 分配 IP、配置网络接口并实现跨节点的 Pod 到 Pod 通信。

## 核心要点
- **核心职责**：为每个 Pod 分配集群内唯一的 IP 地址，配置 Pod 网络命名空间与底层路由或 Overlay 网络，实现**跨节点的 Pod-to-Pod 网络通信（Pod-to-Pod networking across different nodes）**。
- **关键价值**：使不同工作节点上的 Pod 能够进行集群级通信，而不局限于同一宿主机。
- **常见实现**：Calico、Cilium、Flannel、Weave Net 等；许多 CNI 插件（如 Calico、Cilium）同时负责执行 NetworkPolicy 的 L3/L4 访问控制规则。
- **通信范围区分**：同一 Pod 内的容器已经共享网络命名空间，可通过 `localhost` 直接通信，无需调用外部 CNI 插件解决路由。

```text
通信范围速查：
同 Pod 容器  -> 共享 Network Namespace -> localhost 直连（无需 CNI 路由）
同节点 Pod   -> 节点内 CNI/网桥直连     -> 无 NAT
跨节点 Pod   -> CNI Overlay/Underlay 路由 -> CNI 核心职责
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **范围误区**：只处理同一节点上的 Pod 路由不能概括 CNI 的核心职责，其核心考点是**跨节点 Pod 网络互通**。
> - **天然共享误区**：同一 Pod 内容器共享网络命名空间，天然支持 `localhost` 通信，不需要 CNI 再解决路由。
> - **控制面通信误区**：kubelet 与 API Server 之间的安全通信由证书、认证和 TLS API 机制负责，属于控制平面通道，不属于 CNI 职责。
> - **策略混淆**：CNI 负责提供基础网络连通性，NetworkPolicy 在此基础上实施 L3/L4 访问控制，两者互补而非相互替代。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — CNI 为每个 Pod 分配唯一 IP 并接入集群网络。
- **相关概念**：[[Pod-to-Pod Networking]] — CNI 是实现同节点及跨节点 Pod 无 NAT 通信的底层机制。
- **相关概念**：[[Kubernetes NetworkPolicy]] — 依赖支持策略的 CNI 插件将 L3/L4 网络策略下发到节点执行。
- **易混对比**：[[kube-proxy]] — CNI 建立 Pod 间底层网络，kube-proxy 在其上实现 Service 虚拟 IP 转发。
- **命名空间基础**：[[Linux cgroups vs Namespaces]] — Pod 网络隔离基于 Linux Network Namespace。

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 62|Exam 5 Q62]]：考查 CNI 插件的主要功能——为 Pod 分配 IP 并建立跨节点的 Pod 网络通信。
- [[04 - KCNA Practice Exam 4#Question 60|Exam 4 Q60]]：考查 CNI 插件的核心职责——实现不同工作节点之间的 Pod-to-Pod 网络通信。
