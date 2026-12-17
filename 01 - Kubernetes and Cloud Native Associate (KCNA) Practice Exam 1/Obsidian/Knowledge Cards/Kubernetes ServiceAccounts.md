---
title: "Kubernetes ServiceAccounts"
aliases:
  - "Kubernetes 服务账户（ServiceAccount）"
  - "Kubernetes ServiceAccounts"
  - "Service Account Token Projection"
  - "ServiceAccount 令牌挂载"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 3
---

# Kubernetes ServiceAccounts · Kubernetes 服务账户（ServiceAccount）

> [!abstract] 一句话定义
> ServiceAccount 是为 Pod 内应用程序提供 Kubernetes API 认证身份的资源对象，其令牌通过 Projected Volume 自动挂载到 Pod 中供应用安全访问 API Server。

## 核心要点
- **默认账户**：当创建 Pod 未显式指定 `spec.serviceAccountName` 时，Kubernetes 会自动使用所在命名空间下系统预创建的 **`default`** ServiceAccount。
- **最小权限最佳实践**：当 Pod 内应用需要独立于用户凭据安全访问 Kubernetes API 时，最佳实践是创建专用 ServiceAccount，并通过 `RoleBinding` 绑定到仅含必需权限的 `Role`（最小权限原则）。
- **令牌挂载机制**：集群自动将包含 ServiceAccount Token 的 **projected volume** 挂载到 Pod 的固定路径 `/var/run/secrets/kubernetes.io/serviceaccount/token`，供容器内应用向 API Server 认证。
- **自动生命周期管理**：该令牌由 kubelet 在 Pod 初始化时预先配置并挂载，支持自动轮换与审计，避免了硬编码静态令牌或手动挂载 kubeconfig 凭据文件带来的泄露和轮换难题。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **名称误区**：`root` 和 `kube-admin` 并非默认 ServiceAccount 名称，默认账户叫 `default`。
> - **注入方式误区**：Token 不会作为 `KUBERNETES_SERVICE_ACCOUNT_TOKEN` 环境变量注入；Pod 无需主动请求控制平面获取；PVC 是用户申请的持久存储，不用于自动注入令牌。
> - **安全反模式**：把静态 Token 放进未加密的 ConfigMap、手动挂载长期 kubeconfig 卷，或图省事直接放宽 `default` SA 的权限，都违背最小权限原则与内置身份管理机制。

## 知识图谱关联
- **相关概念**：[[Kubernetes Pod]] — Pod 通过 `spec.serviceAccountName` 关联身份，令牌自动挂载到容器文件系统。
- **进阶授权**：[[Kubernetes RBAC]] — 通过 RoleBinding 将 ServiceAccount 与最小权限 Role 绑定，控制其 API 操作范围。
- **认证协同**：[[OpenID Connect (OIDC)]] — OIDC 面向外部用户身份认证，ServiceAccount 面向 Pod 内工作负载身份。
- **易混对比**：[[ConfigMap]] — 静态敏感 Token 不应硬编码在 ConfigMap 中，应使用自动轮换的 SA 令牌挂载。

## 相关题目（共 3 题）
- [[04 - KCNA Practice Exam 4#Question 11|Exam 4 Q11]]：考查 Pod 未指定 Service Account 时自动使用的默认账户是命名空间下的 `default` ServiceAccount。
- [[04 - KCNA Practice Exam 4#Question 13|Exam 4 Q13]]：考查 Pod 应用独立安全访问 K8s API 的最佳实践——创建专用 ServiceAccount 并绑定最小权限 Role。
- [[01 - KCNA Practice Exam 1#Question 18|Exam 1 Q18]]：考查 ServiceAccount 令牌通过 projected volume 自动挂载到 Pod 固定路径的机制。
