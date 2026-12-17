---
title: "Rolling Update and Rollback"
aliases:
  - "Deployment 滚动更新与回滚"
  - "Deployment RollingUpdate Strategy"
  - "Deployment 滚动更新策略"
  - "Deployment Rollout History"
  - "Deployment 发布历史查询（kubectl rollout history）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 3
---

# Rolling Update and Rollback · Deployment 滚动更新与回滚

> [!abstract] 一句话定义
> `RollingUpdate` 是 Deployment 默认的更新策略，通过逐步替换新旧版本 Pod 实现零停机发布；配合发布历史（rollout history）与 `rollout undo` 可快速回滚到稳定版本。

## 核心要点
- **默认更新策略**：`.spec.strategy.type: RollingUpdate` 为默认值，滚动更新时逐步创建新版本 Pod 并终止旧版本 Pod，平滑完成版本切换。
- **可用性控制参数**：`maxSurge`（允许超出期望副本数的最大 Pod 数/比例）与 `maxUnavailable`（更新期间允许不可用的最大 Pod 数/比例，默认均为 25%），确保更新期间服务不中断。
- **查看发布历史**：`kubectl rollout history deployment/api-service` 可查看所有历史修订版本（revisions），对应底层管理的各个 ReplicaSet。
- **记录变更原因**：更新时通过 `--record`（或 CI/CD 写入 `kubernetes.io/change-cause` 注解），可在 `rollout history` 中同时显示每次版本变更的触发原因。
- **执行回滚**：先通过 `rollout history` 确认目标修订版本，再执行 `kubectl rollout undo deployment/api-service --to-revision=<N>` 回滚到指定稳定版本。

```bash
kubectl rollout history deployment/api-service
kubectl rollout undo deployment/api-service --to-revision=2
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆更新策略**：`Recreate` 会先删除所有旧 Pod 再创建新 Pod（存在停机时间）；Blue-Green（蓝绿部署）是双环境整体切换；Canary（金丝雀发布）是先小流量灰度验证，均非默认的 `RollingUpdate`。
> - **混淆职责边界**：`RollingUpdate` 关注增量发布而非回滚本身（回滚由 `kubectl rollout undo` 完成），也不负责流量负载均衡（由 Service 与 kube-proxy 负责）。
> - **错误的历史查询命令**：`kubectl get events` 只显示近期事件而非完整修订历史；`kubectl describe --show-revisions` 是不存在的参数；`kubectl version` 只显示客户端/服务端版本，不接受资源名参数。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — 滚动更新与回滚是 Deployment 管理 ReplicaSet 版本的核心能力
- **相关概念**：[[Deployment Rollout Monitoring]] — 使用 `kubectl rollout status` 实时观察滚动发布进度
- **相关概念**：[[Pod Health Probes]] — 就绪探针配合 `maxUnavailable` 保证新 Pod 就绪后才接入流量
- **易混对比**：[[Canary Deployment]] 与 [[Blue-Green Deployment]] — 区别于原生 RollingUpdate 的灰度与双环境发布策略

## 相关题目（共 3 题）
- [[04 - KCNA Practice Exam 4#Question 5|Exam 4 Q5]]：`RollingUpdate` 策略通过逐步替换 Pod 并借助 `maxSurge`/`maxUnavailable` 避免服务中断
- [[04 - KCNA Practice Exam 4#Question 22|Exam 4 Q22]]：Kubernetes Deployment 默认的更新策略是 `RollingUpdate`
- [[04 - KCNA Practice Exam 4#Question 3|Exam 4 Q3]]：使用 `kubectl rollout history deployment/api-service` 查看历史版本及变更原因以支持回滚
