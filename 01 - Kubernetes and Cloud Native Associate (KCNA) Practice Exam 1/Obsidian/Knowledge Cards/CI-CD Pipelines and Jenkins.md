---
title: "CI-CD Pipelines and Jenkins"
aliases:
  - "CI/CD 流水线与 Jenkins"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 2
---

# CI-CD Pipelines and Jenkins · CI/CD 流水线与 Jenkins

> [!abstract] 一句话定义
> CI/CD 流水线以自动化阶段编排构建、测试和交付过程，Jenkins 则是可通过插件驱动此类流水线的广泛使用的开源自动化服务器。

## 核心要点
- 流水线把构建、单元/集成测试、镜像打包、制品发布和部署等步骤标准化，减少手工操作并提高交付的一致性与效率。
- Jenkins 可编排这些阶段，并通过插件与版本库、容器构建工具、Kubernetes 及通知系统集成。
- CI 强调频繁合并代码并自动验证，CD 强调可重复、自动化的交付与发布；部署到生产后可以接入 GitOps 同步工具。
- Serverless 是运行与计费模型，微服务是架构风格；Kubernetes、Docker 和 Git 分别负责编排、容器打包和版本控制，都不等同于完整的构建—测试—部署自动化流水线。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Jenkins 是自动化服务器和流水线工具，不是代码仓库、容器运行时或集群编排器。
> - “自动交付”不一定代表每次变更都无条件发布到生产；持续交付与持续部署应依据发布审批和自动化策略区分。
> - 直接由流水线 `helm upgrade` 可以完成部署，但与 GitOps 的持续调和、漂移检测和审计机制并不相同。

## 知识图谱关联
- **基础依赖**：[[Continuous Integration (CI)]] — 流水线的构建、测试与频繁集成通常由 CI 阶段承担。
- **相关概念**：[[Docker Multistage Builds]] — 可在流水线的构建阶段生成精简、可复现的容器镜像。
- **相关概念**：[[Argo CD ApplicationSet]] — 接收流水线更新的 Git 声明并自动完成多应用同步。
- **易混对比**：[[GitOps]] — 持续状态调和不能简单等同于传统 CI/CD 流水线。

## 相关题目（共 2 题）
- [[02 - KCNA Practice Exam 2#Question 2|Exam 2 Q2]]：选择适合自动化构建、测试和部署的 CI/CD 流水线方法。
- [[02 - KCNA Practice Exam 2#Question 36|Exam 2 Q36]]：识别广泛用于自动化软件交付的 Jenkins。
