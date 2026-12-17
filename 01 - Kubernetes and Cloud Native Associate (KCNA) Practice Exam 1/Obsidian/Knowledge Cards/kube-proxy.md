---
title: "kube-proxy"
aliases:
  - "kube-proxy 网络代理"
  - "Kube-Proxy"
  - "Kube-Proxy 网络代理"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 1
---

# kube-proxy · kube-proxy 网络代理

> [!abstract] 一句话定义
> kube-proxy 是运行在每个 Kubernetes 节点上的网络代理组件，负责维护节点的 IP 转发规则（如 iptables/IPVS），将发往 Service 的流量路由到后端 Pod。

## 核心要点
- **核心职责**：运行在每个节点上，监听控制面中 Service 与 Endpoints/EndpointSlice 的变化，在节点上维护 IP 转发规则（支持 `iptables`、`IPVS` 等模式）。
- **流量路由**：将发往 Service 虚拟 IP（`ClusterIP:Port`）的请求导向后端健康的 Pod，即使目标 Pod 位于不同的工作节点上。
- **协同关系**：依赖 CNI 提供底层 Pod 网络连通性，依赖 CoreDNS 解析出 Service IP；无头服务（`clusterIP: None`）不经过 kube-proxy 的虚拟 IP 代理。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **组件职责混淆**：`kubelet` 管理节点上 Pod 的生命周期；`API Server` 提供集群 RESTful API 入口；`etcd` 存储集群状态数据——三者均不负责节点上的 Service 流量路由与 IP 规则维护。
> - **范围误区**：kube-proxy 负责 Service 级流量规则，不负责 Pod 网卡创建与跨节点底层网络路由（由 CNI 负责），也不负责外部 HTTP 七层路由（由 Ingress Controller 负责）。

## 知识图谱关联
- **基础依赖**：[[Endpoints and EndpointSlice]] — kube-proxy 根据端点列表生成到后端 Pod 的转发规则。
- **相关概念**：[[Kubernetes Service]] — Service 定义逻辑虚拟 IP，kube-proxy 在节点上实现其实际路由。
- **易混对比**：[[Container Network Interface (CNI)]] — CNI 负责 Pod 网络接口与跨节点连通性，kube-proxy 负责 Service 级负载均衡转发。
- **架构关联**：[[Kubernetes Cluster Architecture]] — kube-proxy 是与 kubelet 并列的核心节点组件。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 29|Exam 1 Q29]]：考查在集群中负责为 Service 路由流量并维护节点 IP 转发规则的组件是 kube-proxy。
