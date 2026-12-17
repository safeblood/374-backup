---
title: "Kubernetes Service Discovery and CoreDNS"
aliases:
  - "Kubernetes 服务发现与 CoreDNS"
  - "Cluster DNS Troubleshooting"
  - "集群 DNS 与 CoreDNS 排障"
  - "CoreDNS"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 4
---

# Kubernetes Service Discovery and CoreDNS · Kubernetes 服务发现与 CoreDNS

> [!abstract] 一句话定义
> Kubernetes 服务发现主要通过 DNS（默认由 CoreDNS 提供）和 Pod 环境变量实现，使集群内应用能够通过稳定的 Service 名称定位并访问后端服务。

## 核心要点
- **两种主要发现模式**：集群内主要服务发现方式是 **DNS**（推荐，动态且支持跨命名空间）和**环境变量**（如 `<SVC_NAME>_SERVICE_HOST` / `<SVC_NAME>_SERVICE_PORT`，仅在 Service 先于 Pod 创建时注入）。
- **CoreDNS 定位**：CoreDNS 是默认的集群 DNS 实现，负责将 Service 名称解析到其虚拟 IP（ClusterIP）；对于 Headless Service，则直接返回后端 Pod 的 IP 列表。
- **DNS 命名规则**：默认情况下，Service 的完整 DNS 名称形如 `<service-name>.<namespace>.svc.cluster.local`，并映射到 Service 的 `ClusterIP`。
- **命名空间与短名称**：同一命名空间内可借助 DNS search path 使用较短名称（如 `service-name` 或 `service-name:port`）；跨命名空间通常需要包含命名空间的名称（如 `service-name.namespace`）。
- **DNS 排障第一步**：排查 Pod 调用内部服务报 `temporary failure in name resolution` 时，首选从故障 Pod 视角验证端到端 DNS 解析——使用 `kubectl exec` 进入故障 Pod 或启动临时 debug Pod，执行 `dig` 或 `nslookup` 查询目标服务名，直接检验 `resolv.conf`、search domains 和 `dnsPolicy`。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **组件职责混淆**：`LoadBalancer` 和 Ingress Controller 主要面向外部流量暴露；kube-proxy 负责基于 IP 的流量路由规则，不做名称解析；CNI 负责 Pod 网络与 IP 配置；ConfigMap、Secret 和存储卷不是主要发现机制；Ingress Controller 负责外部 HTTP/HTTPS 入口，均不替代 CoreDNS 的名称解析。
> - **跨命名空间误区**：跨命名空间访问时仅写裸服务名无法解析，因为默认 search path 只包含当前命名空间、`.svc` 和集群根域。
> - **排障误区**：仅查看 CoreDNS Deployment 日志可能遗漏 Pod/namespace 级问题；重启所有节点 kubelet 具有破坏性且不直接测试解析；删除重建 CoreDNS 过于激进且可能引发进一步故障。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — CoreDNS 为 Service 自动创建 DNS 记录并解析到其虚拟 IP。
- **相关概念**：[[Endpoints and EndpointSlice]] — CoreDNS 对无头服务的解析依赖端点切片中的 Pod IP。
- **相关概念**：[[kubelet]] — 通过 Pod 的 `dnsPolicy`（如 `ClusterFirst`）配置 Pod 的 DNS 解析行为。
- **易混对比**：[[kube-proxy]] — CoreDNS 负责“名字到 IP”的解析，kube-proxy 负责“Service IP 到后端 Pod”的流量转发。
- **工具关联**：[[kubectl exec]] — 用于进入 Pod 内执行 `dig`/`nslookup` 进行 DNS 端到端排障。

## 相关题目（共 4 题）
- [[05 - KCNA Practice Exam 5#Question 26|Exam 5 Q26]]：考查集群内两种主要的服务发现方式——DNS 与 Pod 环境变量。
- [[05 - KCNA Practice Exam 5#Question 56|Exam 5 Q56]]：考查默认 CoreDNS 下 Service 的内部 DNS 暴露格式及命名空间对短名称/跨命名空间解析的影响。
- [[05 - KCNA Practice Exam 5#Question 57|Exam 5 Q57]]：考查负责将集群内服务名称翻译为 IP 地址的组件是 CoreDNS。
- [[01 - KCNA Practice Exam 1#Question 54|Exam 1 Q54]]：考查排查 `temporary failure in name resolution` 的首选步骤——从 Pod 内执行 `dig`/`nslookup` 验证端到端 DNS 解析。
