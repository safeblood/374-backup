---
title: "ConfigMap"
aliases:
  - "ConfigMap 配置字典"
  - "ConfigMap 配置管理"
  - "Kubernetes ConfigMap"
  - "Kubernetes ConfigMap 配置管理"
  - "ConfigMap and Secret"
  - "ConfigMap 与 Secret"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 5
---

# ConfigMap · ConfigMap 配置字典

> [!abstract] 一句话定义
> ConfigMap 是以明文键值对存储非敏感配置数据的 Kubernetes 资源，可通过环境变量或卷挂载文件注入 Pod，实现配置与镜像代码解耦。

## 核心要点
- **非敏感配置存储**：ConfigMap 专门存储非敏感（non-sensitive）键值对配置数据，默认以未加密（plaintext）形式保存，支持配置静态数据加密的是 Secret。
- **注入 Pod 的方式**：支持通过环境变量（`env` / `envFrom`）、命令行参数或挂载卷（Volume）文件提供给容器，使配置与容器镜像/应用代码解耦。
- **与 Secret 的核心区别**：ConfigMap 存非敏感配置且默认明文；Secret 存密码、令牌、私钥等敏感值，支持在显式配置后对静态数据加密。注意 Secret 的 base64 编码不等于加密，两者的 env 和 volume 挂载方式并不互斥。
- **不适用场景**：不应用于存储密码、API 密钥、患者 ID 等敏感信息，也不能替代持久化共享存储；容器启动命令和参数由 Pod spec 的 `command`/`args` 定义。

| 对比项 | ConfigMap | Secret |
| --- | --- | --- |
| 数据类型 | 非敏感配置键值对 | 密码、令牌、私钥等敏感数据 |
| 默认存储 | 明文（plaintext） | Base64 编码（可配置静态加密） |
| 消费方式 | env / envFrom / 命令行参数 / Volume | env / Volume |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **加密与挂载误区**：把 ConfigMap 与 Secret 都视为敏感存储、认为挂载方式互斥，或把默认加密行为说反均错误。
> - **其他资源的定位**：ServiceAccount 是 Pod 访问 API 的身份，EndpointSlice 存 Service 后端网络端点，HPA 管副本扩缩容，Label 是选择用元数据，均不用于存储应用配置。
> - **不是持久存储**：持久化大量业务数据应使用 PersistentVolume 和 PersistentVolumeClaim。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Pod 通过 env、envFrom 或 volume 挂载消费 ConfigMap
- **相关概念**：[[Kubernetes Secrets]] — Secret 用于存储敏感配置并支持加密存储
- **易混对比**：[[PersistentVolume and PersistentVolumeClaim]] — ConfigMap 管配置键值对，PV/PVC 管持久化业务数据

## 相关题目（共 5 题）
- [[01 - KCNA Practice Exam 1#Question 53|Exam 1 Q53]]：ConfigMap 的主要功能是以环境变量或卷文件形式向 Pod 提供非敏感配置数据。
- [[03 - KCNA Practice Exam 3#Question 51|Exam 3 Q51]]：用于存储非敏感键值对配置数据的 API 资源是 ConfigMap。
- [[05 - KCNA Practice Exam 5#Question 51|Exam 5 Q51]]：ConfigMap 与 Secret 的核心区别是前者存非敏感明文配置，后者存敏感数据且支持静态加密。
- [[05 - KCNA Practice Exam 5#Question 55|Exam 5 Q55]]：Pod 配置中使用 ConfigMap 的主要目的是解耦并注入非敏感配置数据。
- [[04 - KCNA Practice Exam 4#Question 55|Exam 4 Q55]]：管理未加密非敏感环境变量键值对的资源是 ConfigMap。
