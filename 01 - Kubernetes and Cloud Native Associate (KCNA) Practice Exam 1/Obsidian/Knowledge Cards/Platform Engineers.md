---
title: "Platform Engineers"
aliases:
  - "平台工程师（Platform Engineers）"
  - "平台工程师"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 1
---

# Platform Engineers · 平台工程师（Platform Engineers）

> [!abstract] 一句话定义
> Platform Engineers 负责设计、构建和维护可扩展、安全、可靠的内部平台，使应用开发者能够高效部署、运行和管理服务。

## 核心要点
- 将集群、网络、存储、CI/CD、观测和开发者自助能力整合为标准化平台。
- 通过抽象复杂基础设施降低应用团队的使用门槛，同时实施安全、可靠性和合规护栏。
- 平台接口和自动化应具备可扩展性，减少重复工单，让开发者自助完成常见交付任务。
- 与开发团队、SRE、安全和 FinOps 等角色协作，但平台工程师的核心产品是可持续演进的平台能力。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 系统管理员更偏维护现有设施，DevOps 工程师更偏开发运维流程协作，网络工程师专注路由与交换等设施。
> - 平台工程师不只是“集群管理员”，还负责面向开发者的自助服务与平台产品体验。
> - 成本优化是 FinOps 的核心，平台工程师可提供成本护栏和资源自助能力。

## 知识图谱关联
- **基础依赖**：[[Infrastructure as Code (IaC)]] — 以代码化方式构建和复制平台基础设施。
- **相关概念**：[[GitOps]] — 可通过声明式交付实现平台与应用的自动化管理。
- **易混对比**：[[Site Reliability Engineering (SRE)]] — SRE 聚焦可靠性工程，平台工程聚焦开发者平台能力。
- **相关概念**：[[FinOps]] — 平台与成本团队可共同提供资源治理和支出优化。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 8|Exam 1 Q8]]：识别建设维护底层平台、赋能开发者的 Platform Engineers。
