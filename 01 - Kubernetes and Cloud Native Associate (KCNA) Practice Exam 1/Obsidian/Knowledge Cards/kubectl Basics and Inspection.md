---
title: "kubectl Basics and Inspection"
aliases:
  - "kubectl 基础命令与集群巡检"
  - "Imperative Pod Creation with kubectl run"
  - "使用 kubectl run 命令式创建 Pod"
  - "Kubectl Cluster and Resource Inspection"
  - "kubectl 集群与资源用量查看"
  - "Scaling Deployments with kubectl"
  - "使用 kubectl scale 扩缩容"
  - "Updating Container Images"
  - "更新容器镜像（kubectl set image）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 5
---

# kubectl Basics and Inspection · kubectl 基础命令与集群巡检

> [!abstract] 一句话定义
> kubectl 提供命令式快速操作（run、scale、set image）与集群巡检（top、api-resources）能力，是日常调试和运维 Kubernetes 的核心工具。

## 核心要点
- **命令式快速创建调试 Pod**：`kubectl run debug-pod --image=busybox -- sleep infinity` 一条命令直接创建临时调试 Pod，`--` 后的命令保持容器持续运行，便于后续进入容器测试网络；相比手写 YAML 再 apply 步骤最少，生产环境更推荐 Git 管理的声明式 YAML。
- **实时资源用量**：`kubectl top nodes` / `kubectl top pods` 显示节点和 Pod 的实际 CPU 与内存使用量（依赖 metrics-server），不是查看分配额度。
- **API 资源类型枚举**：`kubectl api-resources` 列出集群当前所有可用的 API 资源类型及其简称、作用域和所属 API 组；而 `kubectl get all` 仅列出当前命名空间下常见类型的资源实例。
- **手动扩缩容**：`kubectl scale deployment/<name> --replicas=<count>`（如 `kubectl scale deployment/cache --replicas=7`），由 Deployment 控制器据此创建或删除 Pod。
- **更新容器镜像**：`kubectl set image deployment/webserver nginx=nginx:mainline` 直接更新指定容器镜像并触发滚动更新，无需重建 Deployment；若用 `kubectl patch`，JSON 路径必须指向 `spec.template.spec.containers` 而非顶层 `spec.containers`。

| 操作目标 | 推荐命令 |
| --- | --- |
| 快速启动调试 Pod | `kubectl run debug-pod --image=busybox -- sleep infinity` |
| 查看实际资源用量 | `kubectl top nodes` / `kubectl top pods` |
| 列出 API 资源类型 | `kubectl api-resources` |
| 调整副本数 | `kubectl scale deployment/cache --replicas=7` |
| 更新镜像并滚动发布 | `kubectl set image deployment/webserver nginx=nginx:mainline` |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **kubectl create pod 语法错误**：`kubectl create pod <name> --image=...` 不是合法的直接创建语法；`kubectl modify`、`resize`、`update` 也不是有效命令，`--instances`、`--count`、`--pods` 不是合法参数。
> - **top 看实际用量**：不是显示顶层对象、按优先级排序或查看 requests/limits 分配额度。
> - **api-resources ≠ get all**：前者枚举 API 资源类型，后者列出当前命名空间的资源实例。
> - **rollout restart 不换镜像**：它只重启现有 Pod；patch 时漏写 `template.spec` 会导致路径错误。

## 知识图谱关联
- **基础依赖**：[[Metrics Server (metrics.k8s.io)]] — 为 `kubectl top` 提供节点与 Pod 的实时 CPU/内存数据
- **相关概念**：[[Rolling Update and Rollback]] — `kubectl set image` 修改 Pod 模板后触发 Deployment 滚动更新
- **易混对比**：[[kubectl apply]] — `kubectl apply` 使用声明式 YAML 管理资源，`run`/`scale`/`set image` 属于命令式操作

## 相关题目（共 5 题）
- [[02 - KCNA Practice Exam 2#Question 8|Exam 2 Q8]]：最快启动 busybox 调试 Pod 的方式是 `kubectl run debug-pod --image=busybox -- sleep infinity`。
- [[02 - KCNA Practice Exam 2#Question 52|Exam 2 Q52]]：`kubectl top` 的主要功能是显示节点和 Pod 的实时 CPU 与内存使用量。
- [[02 - KCNA Practice Exam 2#Question 54|Exam 2 Q54]]：列出集群中所有可用 API 资源类型（Pod、Service、Deployment 等）的命令是 `kubectl api-resources`。
- [[01 - KCNA Practice Exam 1#Question 47|Exam 1 Q47]]：将 cache Deployment 调整为 7 个实例的命令是 `kubectl scale deployment/cache --replicas=7`。
- [[03 - KCNA Practice Exam 3#Question 16|Exam 3 Q16]]：无需重建 Deployment 即可将 nginx 容器镜像更新为 nginx:mainline 的命令是 `kubectl set image deployment/webserver nginx=nginx:mainline`。
