---
title: "kubectl port-forward"
aliases:
  - "kubectl port-forward"
  - "kubectl port-forward 端口转发"
  - "端口转发"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 1
---

# kubectl port-forward · kubectl port-forward 端口转发

> [!abstract] 一句话定义
> `kubectl port-forward` 用于在本地机器与集群中的 Pod 之间建立一条临时的 TCP 端口转发隧道，常用于本地开发与调试。

## 核心要点
- **基本语法**：`kubectl port-forward pod/my-app 8080:80` 建立从本地机器 `8080` 端口到目标 Pod `80` 端口的直接 TCP 隧道（冒号左侧为本地端口，右侧为 Pod 目标端口）。
- **流量路径**：流量在 **TCP 层**经由 **Kubernetes API Server** 中转——kubectl 与 API Server 建立连接，由 API Server 代理连接到运行该 Pod 的节点上的 **kubelet**，最终抵达容器端口。
- **使用特点**：按需手动建立的临时隧道，整个过程不会创建任何集群级负载均衡资源，常用于本地调试。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **资源创建误区**：`port-forward` 不会动态创建 `8080` 端口的 ClusterIP Service、Ingress 规则、外部 LoadBalancer，也不会通过 DaemonSet 在工作节点上创建代理 Pod。
> - **路由机制误区**：不依赖 Ingress Controller 映射 localhost，也不是绕过 API Server 直接连接节点。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 端口转发的流量经由 API Server 中转代理到目标节点 kubelet。
- **相关概念**：[[kubelet]] — API Server 转发连接至节点 kubelet，再由其接入目标 Pod 网络。
- **易混对比**：[[Ingress]] — Ingress 是面向外部流量的持久化七层路由入口，port-forward 是面向开发者的临时四层调试隧道。
- **工具协同**：[[kubectl exec]] — 同为常用 Pod 调试命令，exec 用于在容器内执行命令，port-forward 用于转发本地端口。
- **网络对比**：[[Kubernetes Service]] — Service 提供集群级稳定入口，port-forward 不创建任何 Service 资源。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 57|Exam 3 Q57]]：考查执行 `kubectl port-forward pod/my-app 8080:80` 时的流量转发机制——经 API Server 中转代理到目标节点 kubelet 的 TCP 隧道。
