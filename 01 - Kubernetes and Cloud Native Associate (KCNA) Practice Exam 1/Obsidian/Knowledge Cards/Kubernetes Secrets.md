---
title: "Kubernetes Secrets"
aliases:
  - "Kubernetes Secret 敏感信息管理"
  - "Kubernetes Secrets"
  - "Kubernetes Secret 默认存储编码（Base64）"
  - "Kubernetes Secrets (Base64 Storage)"
  - "Kubernetes Secrets (TLS)"
  - "Kubernetes TLS 类型 Secret"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 7
---

# Kubernetes Secrets · Kubernetes Secret 敏感信息管理

> [!abstract] 一句话定义
> Kubernetes Secret 是专门用于存储密码、API 密钥、TLS 证书等敏感数据的资源对象，支持通过卷挂载或环境变量注入 Pod，并可配合静态加密与 RBAC 保障安全。

## 核心要点
- **创建命令**：`kubectl create secret` 用于初始化专用 Secret 对象（如存储密码、API 密钥、证书及符合 HIPAA 要求的敏感患者 ID）：
  - 通用敏感信息：`kubectl create secret generic db-secret --from-literal=password=...`
  - TLS 证书：`kubectl create secret tls my-tls --cert=server.crt --key=server.key`，映射到 Secret 的 `tls.crt` 和 `tls.key` 字段。
- **安全消费方式**：支持以卷（Volume）或环境变量（`secretKeyRef`）形式安全挂载到 Pod，供应用、Ingress TLS 终止等标准机制引用。
- **默认存储编码（高频考点）**：Secret 存入 etcd 前默认仅进行 **Base64 编码**（将二进制数据安全表示为 ASCII 文本）。Base64 是**可逆编码而非加密**——默认情况下 Secret 在 etcd 中实际上是未加密（unencrypted）存储的，能访问 etcd 或具备相应 API 权限的人均可读取明文。
- **生产加固**：如需静态加密（encryption at rest），必须显式配置 **EncryptionConfiguration**（如 AES-256 或 KMS 等外部加密工具），并结合最小权限 RBAC 限制 Secret 的读取权限。

```bash
# 创建 TLS Secret
kubectl create secret tls my-tls --cert=server.crt --key=server.key
# 创建通用 Secret
kubectl create secret generic app-cred --from-literal=apikey=s3cr3t
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **命令混淆**：`kubectl create configmap` 存明文非敏感配置；`kubectl create serviceaccount` 定义 Pod 身份；`kubectl create token` 生成临时 SA 令牌而不创建持久存储对象；`kubectl base64 secret` 和 `kubectl create tls-secret` 不是合法命令。
> - **TLS 参数误区**：`secret generic` 搭配 `--tls-cert`/`--tls-key` 无效；TLS 类型必须使用 `--cert` 和 `--key` 而非 `--file`。
> - **加密误区**：Base64 ≠ 加密（默认未使用 AES-256 或集群密钥加密）；RSA 是非对称加密算法，SHA-256 是单向哈希算法，`ETCD-KV` 是存储后端而非编码方式，均不是默认的 Secret 编码方式。

## 知识图谱关联
- **易混对比**：[[ConfigMap]] — ConfigMap 存储非敏感配置，Secret 存储敏感数据并支持静态加密配置。
- **相关概念**：[[etcd]] — Secret 对象最终持久化在 etcd 中，默认仅经 Base64 编码。
- **进阶应用**：[[cert-manager]] — cert-manager 自动签发并续期 TLS 证书，将其写入 Secret 供应用与 Ingress 引用。
- **访问控制**：[[Kubernetes RBAC]] — 通过 Role/RoleBinding 最小化限制对 Secret 的 get/list/watch 权限。
- **相关概念**：[[Immutable ConfigMaps and Secrets]] — 通过 `immutable: true` 防止敏感凭据被意外篡改。

## 相关题目（共 7 题）
- [[03 - KCNA Practice Exam 3#Question 10|Exam 3 Q10]]：考查管理认证凭据时用于初始化专用敏感数据对象的命令是 `kubectl create secret`。
- [[03 - KCNA Practice Exam 3#Question 29|Exam 3 Q29]]：考查在医疗应用中为满足 HIPAA 合规存放加密敏感标识应使用 Secret 资源。
- [[03 - KCNA Practice Exam 3#Question 31|Exam 3 Q31]]：考查 Secret 存入 etcd 前默认应用的数据转换是可逆的 Base64 编码而非加密。
- [[03 - KCNA Practice Exam 3#Question 33|Exam 3 Q33]]：考查用于生成存储机密信息新资源的 kubectl 命令是 `kubectl create secret`。
- [[04 - KCNA Practice Exam 4#Question 47|Exam 4 Q47]]：考查敏感数据写入 etcd 前 Kubernetes 默认应用的编码方式是 Base64。
- [[04 - KCNA Practice Exam 4#Question 49|Exam 4 Q49]]：考查 Secret 默认仅以 Base64 编码未加密存储，需额外配置静态加密才能保护明文。
- [[02 - KCNA Practice Exam 2#Question 50|Exam 2 Q50]]：考查创建 `tls` 类型 Secret 的标准命令及参数（`kubectl create secret tls ... --cert --key`）。
