---
title: "Node Selection and Node Affinity"
aliases:
  - "节点选择与节点亲和性"
  - "nodeSelector"
  - "nodeSelector 节点选择器"
  - "nodeSelector 节点标签调度约束"
  - "NodeSelector Pod Scheduling"
  - "Node Affinity"
  - "节点亲和性与软/硬调度约束"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/scheduling
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Scheduling"
question_count: 8
---

# Node Selection and Node Affinity · 节点选择与节点亲和性

> [!abstract] 一句话定义
> nodeSelector 和 Node Affinity 通过匹配节点标签（Node Labels）控制 Pod 的放置位置，其中 `nodeSelector` 与 `requiredDuringScheduling` 为硬约束，`preferredDuringScheduling` 为软偏好。

## 核心要点
- **nodeSelector（简单硬约束）**：在 Pod `spec` 下直接指定节点标签键值对（如 `environment: production`、`compliance: pci-dss`），强制 Pod 只调度到匹配节点；必须位于 `spec.nodeSelector` 而非 `metadata` 下。
- **Node Affinity（丰富表达式）**：位于 `spec.affinity.nodeAffinity`，支持 `In`、`NotIn`、`Exists` 等操作符，表达更复杂的匹配逻辑。
  - `requiredDuringSchedulingIgnoredDuringExecution`：**硬要求**，无匹配节点则 Pod 处于 Pending（适用于 GPU、生产隔离、机密数据合规场景）。
  - `preferredDuringSchedulingIgnoredDuringExecution`：**软偏好**，优先调度到匹配节点（如 `disktype=nvme`），不可用时仍允许调度到其他节点。
  - `IgnoredDuringExecution` 表示节点标签在运行中发生变化时，不会驱逐已运行的 Pod。
- **Taints 与 Tolerations 的区别**：污点用于“排斥”Pod；容忍仅表示“允许”调度到带污点的节点，不能像 nodeSelector 那样强制选中带特定标签的节点。
- **CPU/内存与地域属性**：CPU、内存容量通过 `requests`/`limits` 影响调度而非 nodeSelector；若要按地域等属性选节点，需先将该属性表达为节点标签。

```yaml
spec:
  nodeSelector:
    environment: production   # 简单硬约束
  affinity:
    nodeAffinity:
      preferredDuringSchedulingIgnoredDuringExecution:  # 软偏好
        - weight: 100
          preference:
            matchExpressions:
              - key: disktype
                operator: In
                values: [nvme]
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **字段位置错误**：`nodeSelector` 写在 `metadata` 下无效；给 Pod 自身打同名 label 只用于标识或被 Service 选中，不影响节点选择。
> - **软硬约束混淆**：Required 和 nodeSelector 是硬约束（不满足则 Pending），Preferred 是软偏好（不满足可降级调度）。
> - **Toleration 不是强制选择器**：它只针对污点放行，不能强制选标签。
> - **其他机制各司其职**：Pod anti-affinity 按 Pod 标签防共置；PDB 保障自愿中断可用性；HPA 管副本数；ConfigMap 与 requests/limits 不做节点标签选择；NetworkPolicy 管流量。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Labels and Selectors]] — nodeSelector 与节点亲和性均基于节点标签匹配
- **相关概念**：[[kube-scheduler]] — 调度器根据 nodeSelector 与 affinity 规则筛选和打分节点
- **易混对比**：[[Pod Disruption Budget (PDB)]] — PDB 限制自愿中断时的副本可用性，不影响节点标签选择

## 相关题目（共 8 题）
- [[01 - KCNA Practice Exam 1#Question 39|Exam 1 Q39]]：要求 GPU Pod 只调度到 `gpu=true` 节点，需使用 requiredDuringSchedulingIgnoredDuringExecution 硬亲和性。
- [[01 - KCNA Practice Exam 1#Question 41|Exam 1 Q41]]：敏感医疗 Pod 强制只运行在 `environment: prod` 节点，应配置 nodeSelector 或 Required 节点亲和性。
- [[01 - KCNA Practice Exam 1#Question 42|Exam 1 Q42]]：满足 `data-classification: confidential` 监管合规的严格节点放置需用 nodeSelector 或 Required 硬约束。
- [[01 - KCNA Practice Exam 1#Question 57|Exam 1 Q57]]：金融审计要求 Pod 仅运行在 `compliance: pci-dss` 节点，使用 nodeSelector 或 Required 节点亲和性。
- [[02 - KCNA Practice Exam 2#Question 29|Exam 2 Q29]]：优先调度到 `disktype=nvme` 节点但不可用时允许运行在其他节点，应使用 PreferredDuringSchedulingIgnoredDuringExecution。
- [[05 - KCNA Practice Exam 5#Question 60|Exam 5 Q60]]：PodSpec 中的 nodeSelector 根据分配给 Node 的标签（Labels）匹配目标节点。
- [[03 - KCNA Practice Exam 3#Question 45|Exam 3 Q45]]：强制交易应用只运行在 `tier: high-performance` 节点，最直接的方法是在 Pod spec.nodeSelector 中配置该标签。
- [[03 - KCNA Practice Exam 3#Question 62|Exam 3 Q62]]：只调度到 `environment: production` 节点的正确配置是 `spec.nodeSelector: {environment: production}`。
