---
title: "Traditional CI/CD Pipeline"
aliases:
  - "传统 CI/CD 流水线阶段"
  - "Traditional CI/CD Pipeline"
  - "传统 CI/CD 流水线"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 1
---

# Traditional CI/CD Pipeline · 传统 CI/CD 流水线阶段

> [!abstract] 一句话定义
> 当 CI/CD 中的 “D” 指 Deployment 时，传统 CI/CD 流水线的基本阶段顺序为 **Build → Testing → Release → Deployment**。

## 核心要点
- **Build（构建）**：先拉取代码、编译并打包为可部署的制品（如二进制包、容器镜像）。
- **Testing（测试）**：对构建出的制品执行单元测试、集成测试等质量验证，确保满足发布标准。
- **Release（发布）**：将通过测试的制品提升为正式发布版本，准备生产发布所需的版本与配置。
- **Deployment（部署）**：最后将正式发布版本部署到目标生产环境。
- **阶段顺序要点**：Testing 不能放在 Build 之前（无制品可测）；当 D 代表 Deployment 时，应保留 `Release` 之后再 `Deployment` 的顺序。

```text
Build → Testing → Release → Deployment
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **颠倒基本顺序**：把 Testing 放在 Build 前违背了“先构建制品再测试制品”的逻辑。
> - **混淆 Delivery 与 Deployment**：把最后阶段写成 Delivery 不符合本题中 “D” 明确代表 Deployment 的设定。
> - **随意插入额外阶段**：额外插入独立的 Security 阶段并非本题所述传统流程中的固定阶段顺序。

## 知识图谱关联
- **相关概念**：[[Continuous Integration (CI)]] — 覆盖 Build 与 Testing 阶段的自动化集成流程
- **相关概念**：[[CI-CD Pipelines and Jenkins]] — 常见的传统 CI/CD 流水线实现工具
- **易混对比**：[[GitOps]] — 云原生声明式交付模式，以 Git 仓库为事实来源驱动 Kubernetes 部署

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 39|Exam 5 Q39]]：当 D 代表 Deployment 时，传统 CI/CD 流水线顺序为 Build → Testing → Release → Deployment
