---
title: "kubectl logs"
aliases:
  - "kubectl logs 日志查看"
  - "Viewing Container Logs"
  - "查看容器日志"
  - "kubectl logs (-f / --follow)"
  - "kubectl logs 实时日志流（-f）"
  - "kubectl logs (Multi-Container Pod)"
  - "多容器 Pod 日志查看（kubectl logs）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 3
---

# kubectl logs · kubectl logs 日志查看

> [!abstract] 一句话定义
> `kubectl logs` 用于读取 Pod 内容器的标准输出日志，支持 `-c` 指定容器、`-p` 查看已终止的上一次实例日志、`-f` 实时跟踪流式输出。

## 核心要点
- **指定容器**：多容器 Pod 使用 `kubectl logs <pod> -c <container>`（或 `--container <container>`）专门获取指定容器日志，例如 `kubectl logs web-app --container app-logger`；单容器 Pod 可省略，多容器 Pod 需明确指定。
- **查看已终止容器日志**：`kubectl logs <pod-name> -c <container-name> -p`（`--previous`）获取上一个已终止容器实例的日志，对诊断 `CrashLoopBackOff` 至关重要。
- **实时日志流**：`-f`（`--follow`）持续流式输出运行中 Pod 的日志，直到用户按 `Ctrl+C` 中断。
- **按标签聚合**：`-l` / `--selector` 用于按标签筛选并聚合多个 Pod 的日志。

| 参数 | 作用 |
| --- | --- |
| `-c` / `--container` | 指定多容器 Pod 中的目标容器 |
| `-p` / `--previous` | 查看上一次已终止容器实例的日志 |
| `-f` / `--follow` | 实时持续流式输出日志 |
| `-l` / `--selector` | 按标签选择多个 Pod 查看日志 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **非法命令与参数**：`kubectl get logs`、`--target`、`--pod-container`、`--component` 均不是合法命令或标志。
> - **describe 不是日志**：`kubectl describe pod` 只显示配置、状态和事件，不显示容器日志。
> - **exec 读不了死容器日志**：`kubectl exec` 只能在运行中的容器内执行命令，无法查看已终止容器日志。
> - **参数不可混淆**：`-f` 是实时跟踪，不是 `--previous` 历史日志，也不是 `-l` 多 Pod 筛选或 `-c` 容器选择。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — 日志来源于 Pod 内容器的标准输出与标准错误流
- **相关概念**：[[Pod Failure Troubleshooting]] — 结合 `-p` 与 `-c` 定位 CrashLoopBackOff 崩溃原因
- **易混对比**：[[kubectl exec]] — exec 在运行中容器内执行新命令，logs 读取容器日志流

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 49|Exam 1 Q49]]：查看多容器 Pod 中已终止容器日志的命令是 `kubectl logs <pod-name> -c <container-name> -p`。
- [[04 - KCNA Practice Exam 4#Question 33|Exam 4 Q33]]：`kubectl logs -f my-pod` 中 `-f` 的作用是实时持续流式输出日志直到中断。
- [[03 - KCNA Practice Exam 3#Question 36|Exam 3 Q36]]：从 web-app Pod 中仅获取 app-logger 容器日志的命令是 `kubectl logs web-app --container app-logger`。
