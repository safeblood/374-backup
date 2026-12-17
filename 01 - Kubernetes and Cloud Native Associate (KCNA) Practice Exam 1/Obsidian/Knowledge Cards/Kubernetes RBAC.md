---
title: "Kubernetes RBAC"
aliases:
  - "Kubernetes 基于角色的访问控制（RBAC）"
  - "Role-Based Access Control (RBAC)"
  - "Kubernetes RBAC"
  - "Kubernetes RBAC (Role vs ClusterRole)"
  - "Kubernetes RBAC and Least Privilege"
  - "Kubernetes RBAC and RoleBinding"
  - "Kubernetes RBAC 与 RoleBinding"
  - "Kubernetes RBAC 与最小权限原则"
  - "基于角色的访问控制"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 5
---

# Kubernetes RBAC · Kubernetes 基于角色的访问控制（RBAC）

> [!abstract] 一句话定义
> Kubernetes RBAC（基于角色的访问控制）是内置的授权机制，通过 Role/ClusterRole 定义 API 权限，再通过 RoleBinding/ClusterRoleBinding 将权限精确授予用户、组或 ServiceAccount。

## 核心要点
- **核心模型**：通过 `Role`（命名空间级权限规则）与 `RoleBinding`（在单个命名空间内将 Role 绑定到 user、group 或 ServiceAccount），以及 `ClusterRole`（集群级权限规则）与 `ClusterRoleBinding`（在全集群范围绑定主体）实现细粒度 API 授权。
- **作用域对比**：

  | 维度 | Role / RoleBinding | ClusterRole / ClusterRoleBinding |
  |---|---|---|
  | 作用范围 | 仅限所在单个命名空间内的资源 | 集群范围（可访问 Node 等集群级资源或跨命名空间资源） |
  | 绑定主体 | 用户、组、ServiceAccount | 用户、组、ServiceAccount |

- **灵活复用**：以 **`RoleBinding` 绑定 `ClusterRole`** 可以将集群级定义的权限限制在**特定命名空间**内生效，便于跨命名空间复用通用权限模板；而 `ClusterRoleBinding` 始终是全集群授权。
- **最小权限原则**：RBAC 是可用于落实最小权限原则（principle of least privilege）的机制，而非自动保证安全——管理员必须只授予完成工作所必需的窄范围权限并定期审计；仅使用 ClusterRoles 反而容易扩大权限范围。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **作用域误区**：Role 不能管理集群级资源（如 Node）；ClusterRole 定义本身不会无条件给所有命名空间授权，具体取决于绑定方式。
> - **主体误区**：Role 和 ClusterRole 都可通过相应 Binding 绑定用户、组或 ServiceAccount，区别仅在**作用域**而非主体类型（并非 Role 只用于用户、ClusterRole 只用于 ServiceAccount）。
> - **最小权限误区**：误以为 RBAC 自动取代最小权限原则，或误以为只用 ClusterRoles 就能保证最小权限（实则集群级权限更宽泛）；RBAC 管控的是 Kubernetes API 访问权限，与 Pod 网络通信无关。
> - **授权模式混淆**：ABAC 基于用户属性（如组、组织角色）；Node 授权仅控制节点相关资源访问；Webhook 授权依赖外部服务，无内置细粒度规则；给所有 ServiceAccount 绑定 `cluster-admin` 会扩大权限风险。

## 知识图谱关联
- **基础依赖**：[[Kubernetes ServiceAccounts]] — Pod 工作负载身份通过 RBAC 绑定获得访问 API Server 的权限。
- **相关概念**：[[Kubernetes API Server]] — RBAC 是 API Server 最核心的内置授权模式（Authorization Mode）。
- **身份认证**：[[OpenID Connect (OIDC)]] — OIDC 负责“你是谁”（认证），RBAC 负责“你能做什么”（授权）。
- **易混对比**：[[ResourceQuota]] — RBAC 控制 API 操作权限，ResourceQuota 限制命名空间的资源消耗配额。
- **安全协同**：[[Kubernetes Secrets]] — 通过 RBAC 最小化限制对敏感 Secret 的读取权限。

## 相关题目（共 5 题）
- [[05 - KCNA Practice Exam 5#Question 63|Exam 5 Q63]]：考查 Role（命名空间级）与 ClusterRole（集群级）在 RBAC 中的作用域差异。
- [[04 - KCNA Practice Exam 4#Question 64|Exam 4 Q64]]：考查 RBAC 与最小权限原则的关系——RBAC 是实现最小权限的机制，但需管理员精确授予窄范围权限。
- [[03 - KCNA Practice Exam 3#Question 61|Exam 3 Q61]]：考查在单个命名空间内将 Role 权限链接到特定主体（如 ServiceAccount）的机制是 RoleBinding。
- [[02 - KCNA Practice Exam 2#Question 63|Exam 2 Q63]]：考查为 Pod/Secret 等命名空间资源授权时 Role 与 ClusterRole 的区别（含 RoleBinding 复用 ClusterRole 限定命名空间）。
- [[01 - KCNA Practice Exam 1#Question 63|Exam 1 Q63]]：考查以对集群内不同资源执行操作提供细粒度控制著称的内置授权模式是 RBAC。
