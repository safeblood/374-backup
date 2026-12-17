---
title: "Cloud Native Architecture Pillars"
aliases:
  - "云原生架构四大支柱"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 1
---

# Cloud Native Architecture Pillars · 云原生架构四大支柱

> [!abstract] 一句话定义
> 按 KCNA 教学模型，云原生架构的四大支柱是微服务、容器、DevOps 和 CI/CD，它们共同支持可独立交付、可移植且快速可靠的应用迭代。

## 核心要点
- **Microservices（微服务）**：将应用拆分为可独立开发、测试、部署和扩展的业务服务。
- **Containers（容器）**：以轻量、可移植的方式打包应用及依赖，为一致交付和编排提供基础。
- **DevOps**：通过开发与运维协作、自动化和共同责任缩短反馈周期。
- **CI/CD**：自动完成构建、测试、交付与部署，提升发布频率、一致性和可靠性。
- 四者相互支撑但不能互相替代；该教学模型中的支柱不是任意云技术或管理方法的集合。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 虚拟机虽常用于云环境，但不属于本题的四大支柱。
> - Serverless 是部署与运行模型，Agile 是开发方法，Big Data 是技术领域，不能替换四支柱中的对应项。
> - 微服务数量和容器使用本身不会自动保证高韧性，仍需容错、观测和发布工程配合。

## 知识图谱关联
- **基础依赖**：[[Containers vs Virtual Machines]] — 理解容器为何成为轻量可移植交付单元。
- **相关概念**：[[Dockerfile]] — 将应用构建为容器镜像的具体方式。
- **相关概念**：[[CI-CD Pipelines and Jenkins]] — 实现 CI/CD 自动交付的工具与流程。
- **相关概念**：[[Microservices Resiliency]] — 微服务拆分带来的关键质量属性是故障隔离与韧性。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 30|Exam 5 Q30]]：识别微服务、容器、DevOps 与 CI/CD 四个支柱。
