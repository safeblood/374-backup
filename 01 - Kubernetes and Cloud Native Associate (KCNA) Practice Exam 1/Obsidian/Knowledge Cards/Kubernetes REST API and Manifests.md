---
title: "Kubernetes REST API and Manifests"
aliases:
  - "Kubernetes REST API 与 YAML 清单"
  - "Kubernetes REST API and Manifests"
  - "Kubernetes REST API Objects"
  - "Kubernetes YAML Manifests"
  - "Kubernetes API Maturity Levels"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 4
---

# Kubernetes REST API and Manifests · Kubernetes REST API 与 YAML 清单

> [!abstract] 一句话定义
> Kubernetes 中的所有资源均以结构化 REST API 对象形式由 API Server 管理，日常配置清单以人类可读的 YAML 编写，API 按 Alpha、Beta、GA 划分成熟度并提供至少 1 年的向后兼容保证。

## 核心要点
- **REST API 对象模型**：Pod、Deployment、Service 等集群资源都是结构化 API 对象，客户端通过 `GET`、`POST`、`PUT`、`PATCH`、`DELETE` 等 HTTP 方法经 API Server 访问和修改；网络传输底层常采用 JSON 编码，YAML 只是声明式清单的常用表示格式。
- **YAML 清单主流地位**：YAML 可读性强、易于编写和维护，适合描述复杂集群配置，是日常编写 Kubernetes 配置清单（Manifests）的主流格式；不应将其简单归类为纯文本或二进制格式。
- **向后兼容保证**：针对已发布的 GA 版本 API 编写的客户端代码，官方保证在发布后**至少 1 年（12 个月）**内保持向后兼容，无需修改即可继续工作。
- **API 成熟度等级**：
  - `Alpha`：实验特性，默认禁用，随时可能变更或移除，仅建议用于短期测试集群。
  - `Beta`：已经过充分测试，通常默认启用，被视为“足够安全”可用于一般用途，但版本迭代间仍可能出现不兼容变更（breaking changes），尚无 GA 的强兼容保证。
  - `GA (Stable)`：最稳定，具有强向后兼容保证，推荐用于关键生产负载。
  - `Deprecated`：已弃用并进入移除通道，不应再用于新开发。

| 成熟度等级 | 默认启用 | 兼容性保证 | 适用场景 |
| --- | --- | --- | --- |
| `Alpha` | 否 | 无，随时可能变更/移除 | 短期实验测试 |
| `Beta` | 是 | 较弱，仍可能不兼容 | 一般用途验证 |
| `GA / Stable` | 是 | 至少 12 个月强向后兼容 | 关键生产环境 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆资源模型与序列化格式**：把集群资源归类为“Text Objects”忽略了其结构化模型；仅称为“JSON/YAML Objects”只强调格式，未准确概括其通过 RESTful API 表示和操作的资源对象模型。
> - **记错兼容周期**：GA API 向后兼容保证是至少 1 年（12 个月），不是 6 个月，官方也未承诺 2 年或 3 年。
> - **混淆 Beta 与 GA/Alpha**：Beta 是“安全可用但仍可能有 breaking changes”；GA 才有完全稳定与强兼容保证；Alpha 默认禁用且实验性；Deprecated 即将移除。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 所有 REST API 请求的统一入口
- **相关概念**：[[kubectl apply]] — 基于 YAML 清单进行声明式资源管理的常用方式
- **相关概念**：[[etcd]] — API 对象的持久化存储后端
- **易混对比**：[[CustomResourceDefinition (CRD)]] — 扩展 API 资源类型时同样遵循 API 成熟度与版本演进规范

## 相关题目（共 4 题）
- [[05 - KCNA Practice Exam 5#Question 36|Exam 5 Q36]]：Pod 和 Service 等资源通过 API Server 以结构化 REST API 对象形式被访问和修改
- [[01 - KCNA Practice Exam 1#Question 62|Exam 1 Q62]]：Kubernetes 配置清单中的 Service 和 Pod 通常以 YAML 对象表示
- [[01 - KCNA Practice Exam 1#Question 50|Exam 1 Q50]]：Kubernetes API 在发布后保证至少 1 年（12 个月）向后兼容
- [[02 - KCNA Practice Exam 2#Question 53|Exam 2 Q53]]：`Beta` 级 API 被视为足够安全可用于一般用途，但仍不保证没有 breaking changes
