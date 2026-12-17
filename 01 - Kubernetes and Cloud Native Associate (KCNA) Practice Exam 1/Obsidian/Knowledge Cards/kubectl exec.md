---
title: "kubectl exec"
aliases:
  - "kubectl exec 容器内命令执行"
  - "kubectl exec 命令"
  - "kubectl Container Selection"
  - "kubectl 多容器定位与调试"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 4
---

# kubectl exec · kubectl exec 容器内命令执行

> [!abstract] 一句话定义
> `kubectl exec` 在运行中的现有容器内启动并执行新进程，配合 `--` 分隔参数和 `-c` 指定容器，可进行交互式终端访问和环境变量检查。

## 核心要点
- **执行新进程**：`kubectl exec` 在运行中的现有容器内启动新命令/进程，可访问容器文件系统和网络命名空间进行排障；配合 `-it`（如 `kubectl exec -it <pod> -- /bin/sh`）开启交互式终端。
- **查看环境变量**：`kubectl exec <pod> -- env` 在默认容器内输出全部环境变量；多容器 Pod 使用 `kubectl exec <pod> -c <container> -- env` 指定目标容器。
- **`--` 分隔符**：双横线 `--` 用于明确区分 kubectl 自身选项与传递给容器内执行的命令及其参数；`env` 这类一次性命令无需 `-it`。
- **多容器日志定位**：`kubectl logs` 使用 `--container` 或 `-c` 指定读取日志的容器，例如 `kubectl logs <pod> -c <container>`。
- **与 attach 的区别**：`kubectl attach` 仅附加到容器主进程的输入输出流，不会创建新进程。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **run / apply / attach 的区别**：`kubectl run` 新建 Pod；`kubectl apply` 应用配置清单；`kubectl attach` 只能交互现有主进程，不能执行新命令。
> - **`--env` 不是 exec 的参数**：`--env` 用于 `kubectl run` 创建时设置环境变量，不能用 `kubectl exec <pod> --env` 查看环境变量。
> - **参数选择**：`-n` 指定命名空间、`-l` 按标签选 Pod、`-i` 开启标准输入，都不能代替 `-c` 指定容器；一次性命令加 `-it` 是多余的。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — exec 作用于运行中 Pod 的指定容器
- **相关概念**：[[kubectl logs]] — 排障时常配合 `-c` 查看目标容器日志
- **易混对比**：[[kubectl port-forward]] — port-forward 转发本地端口访问 Pod 网络，exec 在容器内直接执行命令

## 相关题目（共 4 题）
- [[03 - KCNA Practice Exam 3#Question 1|Exam 3 Q1]]：在现有运行中容器内执行另一个命令使用 `kubectl exec`。
- [[04 - KCNA Practice Exam 4#Question 31|Exam 4 Q31]]：查看活跃容器内环境变量的标准命令是 `kubectl exec <pod> -- env`。
- [[05 - KCNA Practice Exam 5#Question 27|Exam 5 Q27]]：`kubectl logs` 中指定 Pod 内特定容器的命令行参数是 `--container`（或 `-c`）。
- [[05 - KCNA Practice Exam 5#Question 29|Exam 5 Q29]]：列出运行中 Pod 指定容器全部环境变量的命令是 `kubectl exec <pod> -c <container> -- env`。
