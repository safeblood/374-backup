---
title: "Sidecar Pattern"
aliases:
  - "Sidecar 模式（边车容器）"
  - "Sidecar Containers"
  - "Sidecar 边车容器"
  - "Sidecar Pattern (Co-located Containers)"
  - "Sidecar 模式（Pod 内同置容器）"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 2
---

# Sidecar Pattern · Sidecar 模式（边车容器）

> [!abstract] 一句话定义
> Sidecar 模式是在同一个 Pod 中与主应用容器并行运行一个或多个辅助容器，将日志、监控、网络代理等横切关注点从核心业务逻辑中剥离的设计模式。

## 核心要点
- **定义**：Sidecar 容器与主容器同置于一个 Pod（co-located containers），负责日志收集、监控指标导出、配置管理或网络流量代理等支撑性/管理性任务，使主容器专注于核心业务逻辑。
- **共享机制**：同一 Pod 内的所有容器共享同一个**网络命名空间**（可通过 `localhost:<port>` 直接通信，对外共享同一个 Pod IP），并可共享挂载卷（Volumes）交换文件数据。
- **生命周期与扩缩容**：同一 Pod 内的容器作为一个整体被调度和扩缩容；无法在同一 Pod 内根据各自资源使用情况独立扩缩容，如需独立扩缩容应拆分为不同的 Pod/Deployment。
- **典型应用**：服务网格（如 Istio 注入 Envoy sidecar）、日志采集 Agent、配置同步器等。

```yaml
spec:
  containers:
    - name: main-app
      image: my-app:1.0
    - name: log-shipper
      image: fluent-bit:2.0   # sidecar 辅助容器
      volumeMounts:
        - name: logs
          mountPath: /var/log
  volumes:
    - name: logs
      emptyDir: {}
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **主备误区**：主容器负责主要工作负载，Sidecar 不是主容器故障时的备用接管容器，它与主容器并行运行。
> - **定义窄化误区**：虽然部分 Sidecar 处理网络流量，但日志、监控等辅助任务同样属于 Sidecar，处理网络流量并非其唯一定义。
> - **资源误区**：误以为同 Pod 内容器意味着必须使用各自独立的持久存储、必须各自独立访问外部服务，或需要按各自资源独立扩缩容——实际上它们共享网络命名空间与卷，且作为整体扩缩容。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Pod 是 Sidecar 与主容器共享网络命名空间和存储卷的运行边界。
- **相关概念**：[[Linux cgroups vs Namespaces]] — 同 Pod 内容器共享 Network Namespace，因此可通过 localhost 通信。
- **相关概念**：[[Init Container]] — Init 容器在 Pod 启动前按序运行完成初始化，而 Sidecar 与主容器长期并行运行。
- **进阶应用**：[[Service Mesh]] — Envoy 等网格代理正是以 Sidecar 模式注入业务 Pod。
- **易混对比**：[[Deployment]] — Pod 作为整体由控制器管理扩缩容，单个 Sidecar 无法脱离 Pod 独立伸缩。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 43|Exam 1 Q43]]：考查 `sidecar` 容器的定义——在同一 Pod 中与主容器并行运行并处理日志、监控等辅助任务的容器。
- [[04 - KCNA Practice Exam 4#Question 52|Exam 4 Q52]]：考查何时在单个 Pod 内使用同置容器（Sidecar 模式）——需要与主应用共享网络和卷进行日志/监控/代理等辅助协作时。
