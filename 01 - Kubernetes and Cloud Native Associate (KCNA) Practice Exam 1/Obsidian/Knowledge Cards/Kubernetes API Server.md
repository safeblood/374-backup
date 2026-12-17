---
title: "Kubernetes API Server"
aliases:
  - "Kubernetes API Server"
  - "kube-apiserver"
  - "Kubernetes API Server Authorization Modes"
  - "Kubernetes API Server 授权模式"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 2
---

# Kubernetes API Server · Kubernetes API Server

> [!abstract] 一句话定义
> `kube-apiserver` 是 Kubernetes 集群的中央管理实体与统一 RESTful API 入口，负责处理资源请求、执行认证授权与准入控制，并将状态持久化到 `etcd`。

## 核心要点
- **统一交互入口**：为 `kubectl`、控制器、调度器及节点代理等所有客户端提供对 Pod、Service、Deployment 等资源的 RESTful CRUD 操作入口。
- **请求处理链路**：接收请求后依次执行身份认证（Authentication）、授权（Authorization）、准入控制（Admission Control），校验通过后将资源状态写入 `etcd`。
- **只管理定义不执行工作**：API Server 本身只存储和管理资源定义，不直接执行任务或创建 Pod；实际容器创建由节点上的 `kubelet` 配合容器运行时完成。
- **默认授权模式**：在未使用 `--authorization-config` 且未显式指定 `--authorization-mode` 时，API Server 默认授权模式为 `AlwaysAllow`（放行所有请求，不做授权检查）。
- **生产环境授权配置**：`RBAC`（基于角色的访问控制）与 `Node`（节点授权插件）均需显式启用；生产环境（如 kubeadm 集群）通常配置 `--authorization-mode=Node,RBAC`。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **误把存储或控制器当 API 入口**：`etcd` 仅负责存储配置与状态数据，不处理 RESTful 请求；`kube-controller-manager` 运行各类控制器（如 NodeController、ReplicationManager），但不对外提供统一 API；`kubelet` 是节点代理。
> - **误把 RBAC 当作默认值**：原生未显式配置时默认是 `AlwaysAllow` 而非 `RBAC`（kubeadm 等发行版会在安装时主动设置 `Node,RBAC`，容易让人误以为源码默认就是 RBAC）。
> - **混淆其余授权插件**：`AlwaysDeny` 会拒绝所有请求导致集群不可用；`Node` 是基于节点身份的授权插件，均不是 API Server 的默认授权模式。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — API Server 是控制平面的核心中枢
- **基础依赖**：[[etcd]] — API Server 将校验后的资源状态持久化到 etcd
- **相关概念**：[[Kubernetes REST API and Manifests]] — 客户端通过 YAML/JSON 清单向 API Server 发起 RESTful 请求
- **相关概念**：[[Kubernetes RBAC]] — 生产环境用于替代默认 `AlwaysAllow` 的细粒度授权机制
- **易混对比**：[[Metrics Server (metrics.k8s.io)]] — 通过 API 聚合层扩展指标 API，区别于主 API Server 的资源管理职责

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 30|Exam 1 Q30]]：`kube-apiserver` 作为中央管理实体处理集群资源的 RESTful 请求
- [[04 - KCNA Practice Exam 4#Question 19|Exam 4 Q19]]：未使用 `--authorization-config` 时 `--authorization-mode` 默认为 `AlwaysAllow`
