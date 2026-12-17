---
title: "OpenID Connect (OIDC)"
aliases:
  - "OpenID Connect（OIDC）身份认证"
  - "OpenID Connect (OIDC)"
  - "OIDC and JSON Web Tokens (JWT)"
  - "OpenID Connect (OIDC) Authentication"
  - "OpenID Connect 认证协议"
  - "OpenID Connect（OIDC）与 JSON Web Token（JWT）"
  - "OpenID Connect（OIDC）外部身份认证"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 4
---

# OpenID Connect (OIDC) · OpenID Connect（OIDC）身份认证

> [!abstract] 一句话定义
> OpenID Connect（OIDC）是构建在 OAuth 2.0 授权框架之上的标准身份认证协议，使 Kubernetes 能够对接外部身份提供方（IdP）验证用户身份。

## 核心要点
- **协议定位**：OIDC 全称 OpenID Connect，是在 **OAuth 2.0** 授权框架之上构建的身份认证层（Authentication Layer）。
- **与 JWT 的关系**：常通过 **JWT（JSON Web Token，即 ID Token）** 传递用户身份声明（claims）；JWT 是紧凑、URL 安全且经过数字签名的令牌，可验证防篡改。
- **在 K8s 中的作用**：API Server 通过配置 OIDC issuer 与客户端参数验证用户提交的 ID Token，利用外部身份提供方（如 Google、Azure AD、Okta）识别集群用户身份，随后将已认证的用户信息交由授权模块（如 RBAC）判定其操作权限。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **缩写展开误区**：`Open Identity Connectivity`、`Object Identity and Configuration`、`Operational Identity Coordination` 均为虚构展开词。
> - **协议混淆**：OIDC 底层协议是 OAuth 2.0，不是 SSH、SAML（基于 XML 的协议）或 Kerberos（票据认证）。
> - **JWT 误区**：JWT 不是 YAML 配置、系统日志或镜像 manifest。
> - **职责混淆**：OIDC 仅负责**身份认证**，不参与 Secret 静态加密（由 EncryptionConfiguration 负责）、Pod 调度（由 kube-scheduler 负责）或容器运行时环境配置（由 containerd/CRI-O 负责）。

## 知识图谱关联
- **相关概念**：[[Kubernetes API Server]] — API Server 通过 OIDC 配置验证 ID Token 完成外部用户认证。
- **进阶授权**：[[Kubernetes RBAC]] — OIDC 认证后的用户/组信息由 RBAC 进行权限授权。
- **易混对比**：[[Kubernetes ServiceAccounts]] — OIDC 认证集群外部人类用户，ServiceAccount 为 Pod 内应用提供内部身份。
- **架构关联**：[[Kubernetes Cluster Architecture]] — 认证与授权是 API Server 请求处理链路的前置环节。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 20|Exam 1 Q20]]：考查 OIDC 缩写的正确展开——OpenID Connect。
- [[04 - KCNA Practice Exam 4#Question 15|Exam 4 Q15]]：考查 OIDC 集成到 Kubernetes 中的主要功能——对接外部身份提供方进行用户身份认证。
- [[02 - KCNA Practice Exam 2#Question 20|Exam 2 Q20]]：考查 JWT 的特征——紧凑、URL 安全且经数字签名、承载用户身份声明的令牌。
- [[02 - KCNA Practice Exam 2#Question 22|Exam 2 Q22]]：考查 OpenID Connect 构建其上的底层协议是 OAuth 2.0。
