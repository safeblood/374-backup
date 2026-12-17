---
title: "Infrastructure as Code (IaC)"
aliases:
  - "基础设施即代码"
  - "基础设施即代码（IaC）"
  - "Infrastructure as Code"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Infrastructure as Code (IaC) · 基础设施即代码（IaC）

> [!abstract] 一句话定义
> IaC（Infrastructure as Code）是以代码定义、管理和供给基础设施的方法，使环境配置可版本化、可重复并可通过自动化流程交付。

## 核心要点
- 用声明式或命令式代码描述网络、计算、集群及中间件等基础设施，减少控制台手工操作带来的不一致与人工差错。
- 代码进入版本控制后可评审、审计、回滚和协作，并支持不同环境按统一基线重复构建。
- 自动化工具负责计划、供给和变更，持续改进与配置漂移治理可进一步保证实际状态符合代码定义。
- 在 Kubernetes 交付中，IaC 常负责集群与底层资源，应用清单、GitOps 工具则负责集群内工作负载，两者可组合但范围不同。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - IaC 是 **Infrastructure as Code**，不是 Internet and Connectivity、Integrated Application Control 或 Information and Compliance。
> - IaC 不等同于 GitOps：GitOps 强调以版本化仓库为声明式状态的唯一事实来源并由工具持续调和，范围比 IaC 更聚焦。
> - 把资源写成脚本或清单只是形式之一；能否版本控制、重复执行和自动化管理，才是 IaC 的核心价值。

## 知识图谱关联
- **基础依赖**：[[GitOps]] — 常以 Git 中的 IaC 和应用声明驱动自动调和。
- **相关概念**：[[Platform Engineers]] — 负责建设并维护可供开发者使用的底层平台。
- **易混对比**：[[Helm]] — Helm 管理 Kubernetes 应用包，不是通用基础设施供给工具。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 31|Exam 1 Q31]]：考查 IaC 的英文全称及其在云原生与 DevOps 中的含义。
