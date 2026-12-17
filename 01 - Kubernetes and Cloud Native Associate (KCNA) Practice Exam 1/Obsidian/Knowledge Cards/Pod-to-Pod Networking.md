---
title: "Pod-to-Pod Networking"
aliases:
  - "Pod 间网络通信"
  - "Pod 间直接网络通信"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 1
---

# Pod-to-Pod Networking · Pod 间网络通信

> [!abstract] 一句话定义
> Kubernetes 网络模型要求每个 Pod 拥有唯一 IP 且 Pod 间可直接通信，其中同一节点上的 Pod 之间通过直接、无 NAT（NAT-less）的扁平网络进行高效通信。

## 核心要点
- **网络模型原则**：每个 Pod 拥有唯一的 IP 地址；所有 Pod 无需 NAT 即可直接通信；节点上的系统组件（如 kubelet）可通过该网络与 Pod 通信。
- **同节点通信**：同一节点上的 Pod 之间通过节点内的虚拟网桥或 CNI 同节点转发逻辑直接通信，无需 NAT、不依赖外部路由器，也不需要专用消息队列，高效且直接。
- **跨节点通信**：不同节点上的 Pod 之间同样要求无 NAT 直达，由 CNI 插件通过 Overlay 隧道或 Underlay 路由实现。
- **同 Pod 内通信**：同一 Pod 内的多个容器共享同一个网络命名空间，可直接通过 `localhost:<port>` 通信。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **常见误区**：误以为同节点 Pod 通信必须经过 NAT、通过外部路由跳转，或需要引入专用消息队列/外部服务中转。
> - **概念区分**：Pod 间直接通信是底层网络模型（由 CNI 实现），Service 负载均衡（kube-proxy）是在此之上为动态 Pod 集合提供的稳定访问抽象。

## 知识图谱关联
- **基础依赖**：[[Container Network Interface (CNI)]] — CNI 插件实现 Pod 网络命名空间、IP 分配及同节点/跨节点无 NAT 通信。
- **相关概念**：[[Linux cgroups vs Namespaces]] — 每个 Pod 拥有独立的 Linux Network Namespace，同 Pod 内容器共享该命名空间。
- **易混对比**：[[kube-proxy]] — 同节点 Pod 直连不经过 Service NAT，而 Service 访问由 kube-proxy 做地址转换。
- **上层抽象**：[[Kubernetes Service]] — 在动态变化的 Pod 直连网络之上提供稳定的 ClusterIP 入口。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 60|Exam 1 Q60]]：考查同一节点上 Pod 间通信的特征——直接、无 NAT（NAT-less），不依赖外部路由或专用消息队列。
