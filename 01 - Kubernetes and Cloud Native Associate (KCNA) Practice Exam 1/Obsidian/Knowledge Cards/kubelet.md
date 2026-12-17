---
title: "kubelet"
aliases:
  - "kubelet 节点代理"
  - "Kubelet"
  - "Kubelet 节点代理"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 6
---

# kubelet · kubelet 节点代理

> [!abstract] 一句话定义
> `kubelet` 是运行在集群每个工作节点上的节点代理，负责从 API Server 获取分配到本节点的 PodSpec，并协调容器运行时按规范创建、运行、监控和重启容器。

## 核心要点
- **节点级核心代理**：运行在每个 Worker Node 上，确保分配到该节点的 Pod 中的容器按照 `PodSpec` 定义启动、运行并保持健康，同时向 API Server 汇报节点和 Pod 状态。
- **与容器运行时协作**：通过 CRI（Container Runtime Interface）指示 `containerd` 或 `CRI-O` 执行容器的创建、启动、停止、监控与重启。
- **Watch 与调谐**：通过 API Server watch 或接收绑定到本节点的 `PodSpec`，在本地持续调谐容器实际运行状态与期望状态。
- **执行探针与重启策略**：在节点本地执行 `livenessProbe`、`readinessProbe`、`startupProbe`，并根据 `restartPolicy` 对退出容器进行重启。
- **故障排查定位**：当 Pod 已成功调度到某节点但容器始终未创建时，应优先排查该节点上的 `kubelet` 状态及其与容器运行时的通信（CRI socket）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆节点组件与控制平面**：`kube-scheduler` 只负责把 Pod 分配到节点；`etcd` 维护键值存储；`kube-controller-manager` 管理集群级控制循环，均不直接管理单个节点上的容器。
> - **混淆网络代理与容器代理**：`kube-proxy` 虽也运行在每个节点，但负责维护 Service 网络与负载均衡规则，而非容器生命周期管理；CoreDNS 负责 DNS 服务发现。
> - **混淆容器运行时与 kubelet**：容器运行时执行底层容器操作，但不替代 `kubelet` 对 `PodSpec` 的节点级监督与调谐职责。

## 知识图谱关联
- **基础依赖**：[[Container Runtime Interface (CRI)]] — kubelet 通过 CRI 调用底层容器运行时
- **基础依赖**：[[Container Runtimes (runc, containerd, CRI-O)]] — 实际执行容器创建与运行的底层运行时
- **相关概念**：[[Kubernetes Pod]] — kubelet 负责在节点上落地并维持 Pod 规范
- **相关概念**：[[Pod Health Probes]] — kubelet 负责执行存活、就绪与启动探针
- **易混对比**：[[kube-proxy]] — 同为每节点代理，但 kube-proxy 负责网络规则而非容器管理

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 6|Exam 1 Q6]]：主要负责管理节点（Node）的组件是 `kubelet`
- [[01 - KCNA Practice Exam 1#Question 40|Exam 1 Q40]]：运行在每个节点上管理容器生命周期的组件是 `kubelet`
- [[04 - KCNA Practice Exam 4#Question 9|Exam 4 Q9]]：`kubelet` 负责确保节点上的容器按 Pod 规范运行
- [[04 - KCNA Practice Exam 4#Question 48|Exam 4 Q48]]：Pod 已调度但容器未创建时，应优先检查节点上的 `kubelet` 及其与运行时的通信
- [[04 - KCNA Practice Exam 4#Question 61|Exam 4 Q61]]：`kubelet` 在每个工作节点上的核心职责是落实 Pod 规范并管理容器
- [[05 - KCNA Practice Exam 5#Question 43|Exam 5 Q43]]：`kubelet` 确保 Pod 内容器按指定要求运行，区别于控制器与容器运行时
