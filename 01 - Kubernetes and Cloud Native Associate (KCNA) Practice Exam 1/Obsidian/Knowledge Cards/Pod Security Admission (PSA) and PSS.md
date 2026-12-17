---
title: "Pod Security Admission (PSA) and PSS"
aliases:
  - "Pod 安全准入（PSA）与 Pod 安全标准（PSS）"
  - "Pod Security Admission"
  - "Pod Security Standards (PSS)"
  - "Pod Security Standards and Admission"
  - "Pod Security Standards and Security Profiles"
  - "Pod Security Admission (PSA) and Baseline Standard"
  - "Pod 安全标准与准入控制"
  - "Pod 安全标准（PSS）与安全配置文件"
  - "Pod 安全标准（Pod Security Standards）"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 11
---

# Pod Security Admission (PSA) and PSS · Pod 安全准入（PSA）与 Pod 安全标准（PSS）

> [!abstract] 一句话定义
> Pod Security Standards（PSS）定义了三级 Pod 安全基线，而内置准入控制器 Pod Security Admission（PSA）通过命名空间标签在 Pod 创建/更新时执行告警、审计或强制拦截。

## 核心要点
- **PSS 三级安全标准**（约束严格程度从低到高：`Privileged -> Baseline -> Restricted`）：

  | 级别 | 定位与核心约束 |
  |---|---|
  | `Privileged` | 最宽松，几乎不施加安全控制，允许所有 capabilities 与提权，适用于系统级高权限负载。 |
  | `Baseline` | 默认基线（中等限制），允许 root 运行，但阻止已知提权风险（禁特权容器、限制宿主机命名空间与危险 capabilities），兼容大多数常见工作负载。 |
  | `Restricted` | 最严格，强制安全最佳实践：要求非 root 运行、禁止提权、禁止 hostPath/host 网络、默认丢弃所有 capabilities、强制 seccomp，并推荐只读根文件系统。 |

- **PSA 三种执行模式**（通过命名空间 Label 配置）：
  - `enforce`：拒绝（拦截）违反标准的 Pod 创建/更新。
  - `warn`：允许创建，但向用户返回可见警告（如 `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`）。
  - `audit`：将违规记录写入审计日志，不产生创建时警告或拦截。
- **配置命令**：`kubectl label --overwrite ns production pod-security.kubernetes.io/enforce=restricted`（必须使用 `label` 且作用于 `ns`，配合 `--overwrite` 覆盖已有标签）。
- **历史演进**：旧的 `PodSecurityPolicy`（PSP）已在 K8s v1.21 弃用并于 **v1.25 移除**，当前最佳实践是内置 PSA 配合命名空间标签，或由 Kyverno/OPA 等策略工具接替。

```bash
# 强制 restricted 标准（拦截违规 Pod）
kubectl label --overwrite ns production pod-security.kubernetes.io/enforce=restricted
# 仅告警 baseline 违规
kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **级别顺序与特征误区**：严格程度为 `Privileged -> Baseline -> Restricted`；允许 root 运行的是 Baseline，强制非 root 的是 Restricted；Audit 属于执行模式而非安全级别。
> - **配置命令误区**：必须使用 `kubectl label` 作用于 `ns`，`kubectl annotate` 无效；不存在独立的 `PodSecurityAdmission` 配置资源；`MutatingWebhookConfiguration` 需自定义开发；`ResourceQuota` 管资源配额与对象数量；`NetworkPolicy` 管网络流量，无法限制容器提权；`kube-bench` 检查节点 OS 配置；OpenShift 的 SecurityContextConstraints（SCC）不属于标准 Kubernetes 内置控制。
> - **废弃提醒**：PSP 已在 v1.25 移除，不应作为当前最佳实践。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Namespaces]] — PSA 通过命名空间标签对命名空间内的 Pod 统一生效。
- **相关概念**：[[Kubernetes Security Context]] — PSS 在准入层强制要求的非 root、seccomp、capabilities 等字段正是通过 Pod `securityContext` 配置的。
- **进阶补充**：[[Open Policy Agent (OPA)]] — 在内置 PSA 之外提供更灵活的自定义策略校验。
- **易混对比**：[[Kubernetes RBAC]] — RBAC 控制谁能操作 API，PSA/PSS 控制 Pod 能以何种安全姿态运行。
- **框架定位**：[[Cloud Native Security 4C's Framework]] — PSA/PSS 属于 Clusters（集群编排）与 Containers（容器运行时配置）层的安全控制。

## 相关题目（共 11 题）
- [[05 - KCNA Practice Exam 5#Question 45|Exam 5 Q45]]：考查为命名空间设置 baseline 违规告警的命令——`kubectl label --overwrite ns <name> pod-security.kubernetes.io/warn=baseline`。
- [[05 - KCNA Practice Exam 5#Question 47|Exam 5 Q47]]：考查在全集群范围普遍强制非特权 Pod 执行的最佳配置——启用 PSA 并在命名空间应用 `enforce=restricted`。
- [[04 - KCNA Practice Exam 4#Question 43|Exam 4 Q43]]：考查使用内置控制在 `production` 命名空间启用 Baseline 安全基线的方法——打 PSA enforce 标签。
- [[04 - KCNA Practice Exam 4#Question 45|Exam 4 Q45]]：考查 Baseline 安全标准的定义特征——允许 root 但阻止已知提权风险，兼顾安全性与常见负载兼容性。
- [[01 - KCNA Practice Exam 1#Question 24|Exam 1 Q24]]：考查为命名空间内违反 baseline 的 Pod 生成警告的 `kubectl label` 命令写法。
- [[01 - KCNA Practice Exam 1#Question 26|Exam 1 Q26]]：考查多租户命名空间应用 Restricted 级别后的特征——强制非 root、禁止提权、限制 capabilities 等。
- [[01 - KCNA Practice Exam 1#Question 28|Exam 1 Q28]]：考查在命名空间内强制 Restricted 安全标准应配置的 Kubernetes 资源——带 PSA 标签的命名空间（Namespace）。
- [[01 - KCNA Practice Exam 1#Question 59|Exam 1 Q59]]：考查跨所有命名空间直接阻止高权限 Pod 的最佳实践——Pod Security Admission 配合 Restricted 命名空间标签。
- [[02 - KCNA Practice Exam 2#Question 44|Exam 2 Q44]]：考查 Baseline Pod 安全标准的主要特征——中等限制、缓解已知提权风险且兼容典型负载。
- [[02 - KCNA Practice Exam 2#Question 46|Exam 2 Q46]]：考查 Kubernetes 安全配置文件/策略工具的主要功能——在 Pod 级强制安全设置（注意 PSP 已在 v1.25 移除）。
- [[03 - KCNA Practice Exam 3#Question 47|Exam 3 Q47]]：考查 Pod 安全标准从最低到最高强制约束的递进顺序——`Privileged -> Baseline -> Restricted`。
