---
title: "Deployment Rollout Monitoring"
aliases:
  - "Deployment 滚动发布进度监控"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/observability
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Observability"
question_count: 1
---

# Deployment Rollout Monitoring · Deployment 滚动发布进度监控

> [!abstract] 一句话定义
> 使用 `kubectl rollout status deployment/<name>` 可持续跟踪标准 Deployment 的滚动更新，直到发布完成或出现需要处理的状态。

## 核心要点
- 标准命令为 `kubectl rollout status deployment/<name>`，可配合 `-n <namespace>` 指定命名空间。
- 发布成功后可用 `kubectl rollout history deployment/<name>` 查看修订记录。
- 若新版本异常，可用 `kubectl rollout undo deployment/<name>` 回滚到先前版本。
- `status` 关注当前滚动进度，`history` 关注历史修订，`undo` 执行回滚，三者职责不同。

```bash
kubectl rollout status deployment/web -n prod
kubectl rollout history deployment/web -n prod
kubectl rollout undo deployment/web -n prod
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - `kubectl get rollout`、`kubectl monitor deployment/...`、`kubectl track rollout` 都不是跟踪标准 Deployment 发布状态的有效命令。
> - `kubectl get deployment` 可查看资源摘要，但不等同于持续等待滚动发布完成。
> - `rollout undo` 用于回滚，不是查询当前进度。

## 知识图谱关联
- **基础依赖**：[[Rolling Update and Rollback]] — 提供滚动更新策略、修订历史与回滚机制。
- **相关概念**：[[Deployment]] — 被监控的 Kubernetes 工作负载对象。
- **相关概念**：[[kubectl Basics and Inspection]] — 提供发布状态检查所需的基础 kubectl 操作。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 发布状态与告警共同支撑变更风险控制。

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 13|Exam 2 Q13]]：选择实时跟踪 Deployment 滚动发布进度的 `kubectl rollout status`。
