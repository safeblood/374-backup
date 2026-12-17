---
title: "Linux cgroups vs Namespaces"
aliases:
  - "Linux cgroups 与 Namespaces 隔离机制"
  - "Linux cgroups 与 Namespaces 资源隔离"
  - "Linux Network Namespace in Pods"
  - "Pod 内的 Linux 网络命名空间共享"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 2
---

# Linux cgroups vs Namespaces · Linux cgroups 与 Namespaces 隔离机制

> [!abstract] 一句话定义
> Linux Namespaces 隔离容器的系统资源视图，而 cgroups（控制组）负责限制、统计和隔离进程的 CPU、内存等资源用量，二者共同构成容器隔离的底层内核机制。

## 核心要点
- **cgroups（控制组）**：用于限制（limit）、统计（account）和隔离进程或进程组的 CPU、内存等资源用量，是 Kubernetes 实现容器资源配额与限制的底层内核机制（由 kubelet 根据 Pod `resources` 配置维护）。
- **Linux Namespaces**：隔离全局系统资源视图（如 PID、Network、Mount、UTS、User），让容器拥有独立的运行环境，但不直接限制资源用量。
- **Pod 内的 Network Namespace 共享**：同一 Pod 中的多个容器通常共享同一个 Linux Network namespace，因此共享同一 Pod IP 与端口空间，容器间可通过 `localhost` 或 Pod IP 直接通信（需注意端口冲突）。
- **其他命名空间的隔离**：同一 Pod 内各容器的 Mount namespace 和 User namespace 通常保持隔离，以提供独立的文件系统层级和用户 ID 映射。
- **其他 Linux 安全/网络机制**：SELinux 提供基于强制访问控制（MAC）的安全策略；iptables 用于报文过滤与 NAT，二者均不负责进程资源配额限制。

| 内核机制 | 核心作用 | 是否限制资源用量 |
| --- | --- | --- |
| cgroups | 限制与核算 CPU、内存等资源 | 是 |
| Namespaces | 隔离 PID、网络、挂载等系统视图 | 否 |
| SELinux | 强制访问控制（MAC）安全策略 | 否 |
| iptables | 网络报文过滤与 NAT | 否 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Namespaces ≠ 资源限制**：限制进程 CPU/内存用量的是 cgroups，namespaces 只隔离资源视图。
> - **SELinux / iptables 不管配额**：SELinux 管访问控制策略，iptables 管防火墙过滤与 NAT。
> - **Pod 内共享的是 Network namespace**：不是 User、Mount 或 UTS namespace；共享网络意味着可用 `localhost` 互通，但也意味着端口不能冲突。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — kubelet 将 Pod 的 resources 配置转化为节点上的 cgroups 限制
- **相关概念**：[[Kubernetes Pod]] — 同一 Pod 内容器共享 Network namespace 与 Pod IP
- **易混对比**：[[ResourceQuota]] — ResourceQuota 是命名空间级配额对象，cgroups 是节点内核级资源限制机制

## 相关题目（共 2 题）
- [[04 - KCNA Practice Exam 4#Question 2|Exam 4 Q2]]：Kubernetes 用于隔离并限制进程或进程组资源用量的 Linux 特性是 cgroups。
- [[03 - KCNA Practice Exam 3#Question 18|Exam 3 Q18]]：同一 Pod 内的多个容器通常共享 Linux Network namespace，从而可通过 localhost 直接通信。
