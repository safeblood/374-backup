---
title: "Continuous Integration (CI)"
aliases:
  - "持续集成（CI）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Continuous Integration (CI) · 持续集成（CI）

> [!abstract] 一句话定义
> 持续集成是开发者频繁将代码变更合并到共享仓库，并由自动化构建和测试持续验证代码库质量与集成正确性的实践。

## 核心要点
- “Integration（集成）”特别强调把多位开发者的变更频繁合入共享代码库，而不是长期维护难以合并的孤立分支。
- 每次或频繁提交触发自动构建、静态检查和测试，以便尽早发现代码冲突、集成缺陷和功能回归。
- 小批量、频繁集成缩短反馈周期，降低后期一次性大规模合并的风险。
- CI 关注代码库的持续验证；把各交付阶段无缝串联属于更广的持续交付，自动把制品发布到目标环境则更偏持续部署。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要把 CI 与 CD 的流水线编排或生产自动发布混为一谈。
> - “最终产品功能合并”不是 CI 的独特定义；核心是频繁代码集成和自动化验证。
> - CI 成功通过测试并不必然意味着已经完成部署。

## 知识图谱关联
- **基础依赖**：[[CI-CD Pipelines and Jenkins]] — 自动化服务器负责触发并编排 CI 构建测试。
- **相关概念**：[[GitOps]] — CI 可更新 Git 中的发布版本，再由 GitOps 控制器完成交付。
- **易混对比**：[[Traditional CI-CD Pipeline]] — 流水线包含 CI 之外的交付、部署等更广阶段。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 18|Exam 4 Q18]]：考查 CI 中“集成”对频繁合并代码到共享仓库的强调。
