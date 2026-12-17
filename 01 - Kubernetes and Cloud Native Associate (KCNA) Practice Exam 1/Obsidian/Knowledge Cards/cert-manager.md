---
title: "cert-manager"
aliases:
  - "cert-manager"
  - "cert-manager TLS 证书自动化"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 1
---

# cert-manager · cert-manager TLS 证书自动化

> [!abstract] 一句话定义
> cert-manager 是 Kubernetes 生态中广泛使用的 TLS 证书生命周期自动化控制器，负责自动签发、续期证书并将证书与私钥存入 Kubernetes Secret。

## 核心要点
- **自动化机制**：作为集群控制器监听证书申请资源（如 `Certificate`、`Issuer`/`ClusterIssuer`），向 ACME（如 Let's Encrypt）或私有 CA 自动签发、续期和维护 TLS 证书。
- **交付方式**：将签发的证书及私钥保存为标准 `kubernetes.io/tls` 类型的 **Kubernetes Secret**（含 `tls.crt`、`tls.key` 字段）。
- **应用集成**：业务应用、Ingress 或其他资源通过标准 Secret 引用方式（卷挂载或环境变量）获得 TLS 材料；使用 Secret 而不是 ConfigMap，是因为证书和私钥属于敏感数据。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **机制混淆**：cert-manager 的核心交付机制是写入 Kubernetes Secret，而不是 ConfigMap、sidecar 注入或自定义证书 API；应用可通过 Secret 的卷挂载或环境变量等标准 Kubernetes 机制使用证书。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Secrets]] — cert-manager 将自动化签发的证书和私钥存储在 TLS Secret 中。
- **相关概念**：[[Ingress]] — Ingress 通过引用 cert-manager 生成的 TLS Secret 实现自动 HTTPS 证书续期。
- **易混对比**：[[ConfigMap]] — 证书与私钥属于敏感数据，应存入 Secret 而非 ConfigMap。
- **安全协同**：[[Kubernetes RBAC]] — 需限制对 cert-manager 生成的私钥 Secret 的访问权限。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 49|Exam 5 Q49]]：考查 cert-manager 实现 TLS 证书自动化的方式——自动签发和续期证书并保存到 Kubernetes Secret 供应用标准引用。
