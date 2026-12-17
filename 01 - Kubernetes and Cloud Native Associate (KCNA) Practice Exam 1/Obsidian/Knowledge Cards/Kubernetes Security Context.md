---
title: "Kubernetes Security Context"
aliases:
  - "Kubernetes 安全上下文（SecurityContext）"
  - "Security Context 与安全策略的对比"
  - "Security Contexts vs Security Policies"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 2
---

# Kubernetes Security Context · Kubernetes 安全上下文（SecurityContext）

> [!abstract] 一句话定义
> Kubernetes Security Context（`securityContext`）在 Pod 或容器级别定义工作负载的运行时安全属性，如运行用户、capabilities、只读根文件系统和 SELinux 标签。

## 核心要点
- **核心职能**：定义 Pod 或容器级别的安全执行设置，包括运行用户/组（`runAsUser`、`runAsGroup`、`runAsNonRoot`）、文件系统权限（`fsGroup`、`readOnlyRootFilesystem`）、Linux capabilities 及 SELinux 标签等，部分设置可作用于 Pod 内全部容器。
- **作用层级对比**：Security Context 作用于节点上的容器/Pod 执行与运行时层面；Security Policies（如 Kyverno 策略、OPA Gatekeeper，及已移除的 PodSecurityPolicy）作用于集群控制平面准入层，定义并强制全集群或命名空间遵守的安全规则。
- **历史演进**：PodSecurityPolicy（PSP）已在 Kubernetes 1.25 中移除，由 Pod Security Admission（PSA，实施 PSS）及 Kyverno、OPA Gatekeeper 等策略引擎接替。
- **职责边界**：网络隔离由 NetworkPolicy 负责；资源约束由 Requests、Limits 和 ResourceQuota 负责；节点防火墙与访问控制属于 Node Security。

| 维度 | Security Context | Security Policies（PSA / Kyverno / OPA） |
| --- | --- | --- |
| 作用范围 | 单个 Pod 或容器 | 集群或命名空间级准入控制 |
| 工作层面 | 节点运行时执行层 | 控制平面 API 准入层 |
| 典型配置 | `runAsNonRoot`、只读根文件系统 | 校验是否强制非 root、禁止特权容器 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **范围不可颠倒**：不是“策略只针对单个容器而 Context 针对整个集群”，恰好相反。
> - **网络与配额不归 Context 管**：NetworkPolicy 管 Pod 间流量隔离；Requests/Limits/ResourceQuota 管 CPU/内存资源总量；节点加固属于 Node Security。
> - **PSP 已废弃**：答题时若涉及新版 Kubernetes，应选 Pod Security Admission（PSS）而非 PodSecurityPolicy。

## 知识图谱关联
- **基础依赖**：[[Pod Security Admission (PSA) and PSS]] — PSA 在准入阶段校验 Pod 的 securityContext 是否符合 PSS 要求
- **相关概念**：[[Dockerfile]] — Dockerfile 的 USER 指令与运行期 securityContext 共同决定容器进程权限
- **易混对比**：[[Kubernetes NetworkPolicy]] — NetworkPolicy 管网络流量隔离，SecurityContext 管进程与文件系统安全属性

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 11|Exam 5 Q11]]：Security Context 的主要职能是定义 Pod 或容器级别的运行用户、权限和 SELinux 等安全设置。
- [[03 - KCNA Practice Exam 3#Question 49|Exam 3 Q49]]：Security Context 作用于节点容器运行时层，而 Security Policies 在控制平面准入阶段强制集群级安全规则。
