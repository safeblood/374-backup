---
title: "Argo Workflows"
aliases:
  - "Argo Workflows"
  - "Argo 工作流"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Argo Workflows · Argo Workflows

> [!abstract] 一句话定义
> Argo Workflows 是运行于 Kubernetes 的工作流编排引擎，用声明式步骤图表达复杂并行任务、依赖关系及条件、循环和重试逻辑。

## 核心要点
- 使用 YAML 或 JSON 定义多步骤工作流，步骤和 DAG 可以表达顺序依赖、并行执行与复杂流程控制。
- 每个任务在 Kubernetes 中作为容器/Pod 运行，适合数据处理、CI、模型训练和多阶段批处理。
- 支持条件、循环、重试、超时与制品传递等能力，相比单个 Job 更适合复杂工作流。
- 它与 Argo CD 同属 Argo 项目生态，但前者编排计算工作流，后者负责 GitOps 应用交付。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Kubernetes Job 适合运行至完成的批任务，但不专长于复杂多步骤、并行和条件工作流。
> - Helm 是应用包管理器，Prometheus 是指标监控系统，均不承担工作流编排。
> - Argo Workflows 不是 Argo CD ApplicationSet 的别名，也不负责 Git 仓库持续同步。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — 工作流任务通常以容器和 Pod 形式执行。
- **易混对比**：[[CronJob and Job]] — Job 面向运行至完成的单一或简单并行批任务。
- **相关概念**：[[Argo CD ApplicationSet]] — 同属 Argo 生态但分别负责工作流与应用交付。
- **易混对比**：[[Helm]] — Chart 管理应用安装，不编排复杂任务步骤。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 5|Exam 5 Q5]]：识别用于编排 Kubernetes 复杂并行工作流与批任务的 Argo Workflows。
