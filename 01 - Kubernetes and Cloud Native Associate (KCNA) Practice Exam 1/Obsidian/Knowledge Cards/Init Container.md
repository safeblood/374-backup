---
title: "Init Container"
aliases:
  - "Init Container（初始化容器）"
  - "Init Containers"
  - "Init Containers with Persistent Volume Claims"
  - "Init 容器与持久卷声明（PVC）组合"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 2
---

# Init Container · Init Container（初始化容器）

> [!abstract] 一句话定义
> Init Container 是在 Pod 内主应用容器启动之前按顺序串行执行并运行至完成的一次性容器，用于完成应用启动所必需的预置与初始化任务。

## 核心要点
- **顺序执行至完成**：在 `spec.initContainers` 中定义，按声明顺序依次执行，前一个成功退出（退出码为 0）后才会启动下一个；全部成功后主应用容器才开始启动。
- **典型用途**：准备目录、下载文件、拉取依赖、生成或等待配置就绪等应用启动前置条件（配置环境变量只是可能用途之一，并非全部定义）。
- **结合 PVC 初始化持久数据**：将 Init Container 与 `PersistentVolumeClaim`（PVC）挂载结合，可在主应用启动前完成持久卷上的数据准备，例如在持久卷上初始化数据库表结构（database schema）。
- **失败处理**：若 Init Container 失败退出，Kubernetes 会根据 Pod 的 `restartPolicy` 反复重启该 Init Container，主应用容器会一直等待。
- **资源特性**：与主容器不同，Init Container 不支持 `livenessProbe`、`readinessProbe` 或 `startupProbe`；若配置了多个 Init Container 的 `requests`/`limits`，Pod 的有效调度资源会取各阶段最大值。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **以偏概全**：把“初始化环境变量”当作 Init Container 的全部定义，忽略了目录准备、数据下载与依赖等待等更广泛用途。
> - **职责误判**：Init Container 不天然等同于额外的安全隔离机制，也不负责持续管理主应用容器运行期间产生的日志（日志采集通常由 Sidecar 或节点级 DaemonSet 负责）。
> - **场景混淆**：将 `Init Containers + PVC` 的持久数据初始化场景与实时流数据处理、无状态应用动态扩缩容（HPA）或网络访问控制（NetworkPolicy）混淆；无状态应用通常也不需要挂载 PVC。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Init Container 是 Pod 生命周期中主容器启动前的串行初始化阶段
- **相关概念**：[[PersistentVolume and PersistentVolumeClaim]] — 通过挂载 PVC 在持久卷上完成数据库 schema 等预初始化
- **相关概念**：[[StatefulSet]] — 常结合 `volumeClaimTemplates` 与 Init Container 初始化有状态实例
- **易混对比**：[[Sidecar Pattern]] — Init Container 运行至完成即退出，而 Sidecar 与主容器并行持续运行

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 52|Exam 5 Q52]]：Init Container 的核心用途是在主容器启动前执行预启动/初始化任务
- [[04 - KCNA Practice Exam 4#Question 26|Exam 4 Q26]]：Init Container 结合 PVC 可在主应用启动前完成持久化数据准备（如初始化数据库表结构）
