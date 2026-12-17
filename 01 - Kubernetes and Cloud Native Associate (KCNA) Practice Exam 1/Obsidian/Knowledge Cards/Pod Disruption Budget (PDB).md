---
title: "Pod Disruption Budget (PDB)"
aliases:
  - "Pod 中断预算（PDB）"
  - "Pod Disruption Budget"
  - "PodDisruptionBudget (PDB)"
  - "PodDisruptionBudget"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 5
---

# Pod Disruption Budget (PDB) · Pod 中断预算（PDB）

> [!abstract] 一句话定义
> PodDisruptionBudget（PDB）用于在节点排空、升级驱逐等自愿中断（voluntary disruptions）期间，通过 `minAvailable` 或 `maxUnavailable` 保障应用的最低可用副本数。

## 核心要点
- **保障自愿中断可用性**：管理员执行 `kubectl drain` 维护或升级节点时，`kubectl drain` 会检查 PDB 的 `disruptionsAllowed`，避免一次性驱逐过多 Pod 破坏服务可用性。
- **合法 spec 字段**：`minAvailable`（必须保持可用的最小 Pod 数量或百分比）与 `maxUnavailable`（允许同时不可用的最大 Pod 数量或百分比），二者通常只设其一，并配合 `selector` 选择目标 Pod。
- **百分比向上取整规则**：`maxUnavailable` 的百分比计算结果**向上取整**。例如 10 副本设置 `maxUnavailable: 41%`（`10 × 0.41 = 4.1 → 5`），允许 5 个不可用（仅剩 50% 可用）；若要求至少 60% 可用（6 个 Pod），应显式设置 `minAvailable: 60%` 或 `minAvailable: 6`。
- **状态字段区分**：`availablePods`、`desiredHealthy`、`currentHealthy`、`disruptionsAllowed` 属于 `status` 字段，用于观察当前状态而非配置预算。

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: web-pdb
spec:
  minAvailable: 60%        # 或 maxUnavailable: 2
  selector:
    matchLabels:
      app: web
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **非法字段名**：`podMinimum`、`disruptionThreshold`、`requiredPods`、`availabilityThreshold`、`voluntaryMin`、`minPods` 均不是 PDB 合法字段；`minReplicas` 属于 HPA 等自动扩缩容字段而非 PDB API。
> - **混淆 status 与 spec**：`availablePods` 是状态字段而非配置字段；计算 `maxUnavailable` 百分比时忽略向上取整会导致可用副本数算错。
> - **不防护非自愿中断**：PDB 只约束自愿驱逐，不能防护节点意外宕机等非自愿中断，也不会在节点宕机时自动跨节点重启 Pod。
> - **与 HPA/存储/网络混淆**：PDB 不分配持久存储、不做负载均衡，也不按资源使用率自动扩缩容（那是 HPA 的职责），也不按资源用量排列中断优先级。

## 知识图谱关联
- **基础依赖**：[[Node Cordoning and Draining]] — `kubectl drain` 执行排空时检查 PDB 以限制自愿驱逐数量
- **相关概念**：[[Deployment]] — PDB 通过 selector 关联 Deployment/StatefulSet 管理的 Pod
- **相关概念**：[[Pod Health Probes]] — Pod 的就绪状态影响 PDB 统计的 `availablePods`
- **易混对比**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 按负载自动扩缩容，PDB 只保障自愿中断期间的可用副本底线
- **易混对比**：[[ResourceQuota]] — ResourceQuota 限制命名空间资源用量，与可用性预算无关

## 相关题目（共 5 题）
- [[05 - KCNA Practice Exam 5#Question 44|Exam 5 Q44]]：PDB 在自愿中断期间限制可同时中断的副本数量，维持最低可用副本数
- [[02 - KCNA Practice Exam 2#Question 4|Exam 2 Q4]]：PDB 中指定自愿中断期间必须保持可用的最小 Pod 数量的字段是 `minAvailable`
- [[02 - KCNA Practice Exam 2#Question 51|Exam 2 Q51]]：10 副本要求至少 60% 可用时，最佳设计是设置 `minAvailable: 60%`（`maxUnavailable: 41%` 会因向上取整仅留 50% 可用）
- [[03 - KCNA Practice Exam 3#Question 3|Exam 3 Q3]]：`minAvailable` 确保在自愿节点维护期间保持指定数量的 Pod 可用
- [[04 - KCNA Practice Exam 4#Question 44|Exam 4 Q44]]：PDB 通过 `minAvailable`/`maxUnavailable` 在节点排空等自愿中断期间维持健康副本底线
