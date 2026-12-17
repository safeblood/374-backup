---
title: "Kubernetes Namespaces"
aliases:
  - "Kubernetes 命名空间（Namespaces）"
  - "Kubernetes Namespaces"
  - "Kubernetes Default Namespaces"
  - "Kubernetes 默认命名空间"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 1
---

# Kubernetes Namespaces · Kubernetes 命名空间（Namespaces）

> [!abstract] 一句话定义
> Namespace 是 Kubernetes 集群内逻辑隔离资源并划分名称作用域的机制，安装后默认包含 `default`、`kube-system`、`kube-public` 和 `kube-node-lease` 四个命名空间。

## 核心要点
- **`default`**：存放未显式指定命名空间的用户应用与资源，日常开发测试的默认归属地。
- **`kube-system`**：存放 Kubernetes 系统组件对象（如 API Server、Controller Manager、Scheduler、CoreDNS、kube-proxy 等静态 Pod 或系统服务）。
- **`kube-public`**：用于存放集群级公共信息（如集群签名 ConfigMap），通常允许未经认证的公开读取。
- **`kube-node-lease`**：存放节点租约（Lease）对象，通过节点心跳租约机制支撑高频率的节点存活检测，减轻 API Server 与 etcd 压力。
- **作用边界**：Namespace 提供对象名称唯一性作用域，并可配合 `ResourceQuota`、`LimitRange` 和 RBAC 实现多团队资源配额与权限隔离，但**不提供节点级物理隔离，也不直接保证 Pod 跨节点分布**。

| 默认命名空间 | 主要用途 |
| --- | --- |
| `default` | 未指定命名空间的用户资源 |
| `kube-system` | 集群系统组件对象 |
| `kube-public` | 可公开读取的集群公共信息 |
| `kube-node-lease` | 节点租约（Lease）与心跳对象 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **臆造默认命名空间**：`kube-node`、`kube-config`、`kube-services`、`kube-controller`、`kube-scheduler` 均不是默认命名空间，不要按组件名望文生义。
> - **遗漏默认项**：容易漏掉 `default` 或 `kube-public`；完整集合必须是上述四个。
> - **过度理解隔离能力**：Namespaces 不等同于多用户安全隔离或节点调度约束，仅用于安全隔离是片面的，且不能保证 Pod 跨节点分布。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — Namespace 是集群内划分逻辑资源边界的对象
- **相关概念**：[[ResourceQuota]] — 在指定命名空间内强制实施聚合资源上限
- **相关概念**：[[Kubernetes RBAC]] — Role/RoleBinding 在命名空间内授权，配合 Namespace 实现多租户隔离
- **相关概念**：[[Kubernetes Labels and Selectors]] — 命名空间内仍通过 Labels/Selectors 进行细粒度资源分组

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 56|Exam 3 Q56]]：Kubernetes 默认创建的四个命名空间是 `default`、`kube-system`、`kube-public`、`kube-node-lease`
