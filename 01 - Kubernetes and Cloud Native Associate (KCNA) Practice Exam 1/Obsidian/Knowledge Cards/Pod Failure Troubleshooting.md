---
title: "Pod Failure Troubleshooting"
aliases:
  - "Pod 常见故障排查"
  - "Pod Failure Troubleshooting"
  - "CrashLoopBackOff Troubleshooting"
  - "CrashLoopBackOff 故障排查"
  - "Kubernetes Pod Troubleshooting"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 5
---

# Pod Failure Troubleshooting · Pod 常见故障排查

> [!abstract] 一句话定义
> 排查 Pod 故障应优先通过 `kubectl describe pod <name>` 查看事件与退出码，区分容器启动后的 `CrashLoopBackOff`（应用异常退出）与启动前的 `ImagePullBackOff`（镜像拉取失败）。

## 核心要点
- **首选诊断步骤**：Pod 陷入 `CrashLoopBackOff` 或 `ImagePullBackOff` 时，首先执行 `kubectl describe pod <name>` 查看 `Events`、`Last State`（上次终止原因与退出码）及重启策略。
- **CrashLoopBackOff（启动后崩溃）**：容器成功启动但立即以非零退出码（non-zero exit code）退出，最常见原因是应用在启动阶段抛出未处理的异常（如缺少环境变量、配置错误、数据库迁移脚本失败、依赖加载失败）；kubelet 会进行指数退避重启（10s、20s、40s…最长 5 分钟）。
- **配合日志定位根因**：使用 `kubectl logs <pod-name> --previous` 查看上一次崩溃容器的日志（数据库迁移失败等场景尤其关键），多容器 Pod 需加 `-c <container-name>` 指定容器。
- **ImagePullBackOff（拉取失败）**：发生在容器启动之前；最常见且最易排查的原因是镜像名或 tag 拼写错误，应先用 `kubectl describe pod` 检查 Events 及 spec 中的镜像引用，其次检查镜像仓库认证凭证（imagePullSecrets）是否过期。

| 现象 | 发生阶段 | 最常见原因 | 首选排查命令 |
| --- | --- | --- | --- |
| `CrashLoopBackOff` | 容器启动后退出 | 应用未捕获异常、配置/环境变量缺失、迁移脚本错误 | `kubectl describe pod <name>` + `kubectl logs --previous` |
| `ImagePullBackOff` | 容器启动前 | 镜像名/tag 拼写错误、仓库凭证过期 | `kubectl describe pod <name>` 查看 Events |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆崩溃与拉取失败**：`CrashLoopBackOff` 是启动后异常退出；镜像仓库缺少认证导致的是 `ImagePullBackOff`，发生在启动之前。
> - **误判资源与网络因素**：CPU request/limit 过低通常导致 throttling（节流、延迟升高）而不会直接杀死进程；NetworkPolicy 阻断出口流量或 DNS 解析错误通常会伴随明确的连接/解析报错，而非启动后立即非零退出的最普遍原因。
> - **盲目操作**：未诊断就调大资源 limits 属于盲目试错；一开始就重启节点容器运行时破坏性强；扩容只缓解副本不足而非定位崩溃根因；节点级 `journalctl` 范围过大，不如 Pod 专属 Events 聚焦。

## 知识图谱关联
- **基础依赖**：[[kubectl Basics and Inspection]] — 使用 `kubectl describe pod <name>` 查看 Pod 专属事件与退出码
- **基础依赖**：[[kubectl logs]] — 使用 `kubectl logs <pod> --previous` 查看崩溃容器的上一次日志
- **相关概念**：[[Kubernetes Pod]] — 理解 Pod 生命周期阶段与重启策略有助于区分故障阶段
- **相关概念**：[[Pod Health Probes]] — 存活探针持续失败也会触发容器重启
- **相关概念**：[[kubelet]] — 负责在节点上执行容器重启与指数退避
- **相关概念**：[[Kubernetes Secrets]] — 镜像拉取凭证过期需检查 imagePullSecrets

## 相关题目（共 5 题）
- [[01 - KCNA Practice Exam 1#Question 61|Exam 1 Q61]]：Pod 陷入 CrashLoopBackOff 时优先用 `kubectl describe` 检查该 Pod 的事件以定位崩溃原因
- [[04 - KCNA Practice Exam 4#Question 42|Exam 4 Q42]]：应用启动后立即以非零退出码退出，最可能原因是启动阶段抛出未处理的异常
- [[03 - KCNA Practice Exam 3#Question 17|Exam 3 Q17]]：容器启动成功后几分钟内进入 CrashLoopBackOff，最可能是应用运行时初始化异常（如缺少配置/环境变量）
- [[03 - KCNA Practice Exam 3#Question 32|Exam 3 Q32]]：排查 ImagePullBackOff 的第一步是用 `kubectl describe pod` 检查事件并核对镜像名与 tag 拼写
- [[02 - KCNA Practice Exam 2#Question 62|Exam 2 Q62]]：数据库迁移时反复 CrashLoopBackOff，应通过 `kubectl describe pod` 查看退出码并配合 `kubectl logs --previous` 定位应用层根因
